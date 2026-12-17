# Database

PostgreSQL in Docker (`postgres:18`). SQLAlchemy 2.1 ORM with typed `Mapped[...]` columns.
Schema changes only through Alembic migrations.

## 1. Conventions

- Table names: plural, snake_case. Column names: snake_case.
- Primary keys: `id bigint GENERATED ... AS IDENTITY`. In SQLAlchemy: `BigInteger` with
  `Identity()` (to verify the exact construct in the SQLAlchemy 2.1 docs before writing the
  model).
- Natural keys for content: `slug` (topics, lessons) and `key` (exercises, choices). The
  importer matches on them, never on `id`.
- Timestamps: `timestamptz`, stored in UTC. `created_at` and `updated_at` default to `now()`
  on the server side.
- Soft delete for content: `archived_at timestamptz NULL`. NULL means active.
- Constraint names follow a naming convention set on `MetaData`, so Alembic generates stable
  names (`pk_`, `fk_`, `uq_`, `ck_`, `ix_`).

## 2. Diagram

```text
topics 1 ── * lessons 1 ── * exercises 1 ── * accepted_answers   (fill_blank only)
                                     1 ── * choices            (multiple_choice only)
users 1 ── * attempts * ── 1 exercises
attempts * ── 0..1 choices
```

## 3. Tables

### topics

| Column | Type | Rules |
| --- | --- | --- |
| id | bigint identity | PK |
| slug | varchar(80) | unique, not null |
| title | varchar(120) | not null |
| description | text | not null |
| position | integer | not null, order in the topic list |
| archived_at | timestamptz | null |
| created_at, updated_at | timestamptz | not null |

### lessons

| Column | Type | Rules |
| --- | --- | --- |
| id | bigint identity | PK |
| topic_id | bigint | FK topics.id, not null |
| slug | varchar(120) | unique, not null |
| title | varchar(160) | not null |
| body_md | text | not null, lesson text in PT-PT markdown |
| difficulty | smallint | not null, CHECK between 1 and 3 |
| position | integer | not null, order inside the topic |
| source_ref | varchar(200) | null, where the lesson came from (gotcha id, chat date) |
| content_hash | char(64) | not null, sha256 of the source file, lets the importer skip unchanged files |
| archived_at | timestamptz | null |
| created_at, updated_at | timestamptz | not null |

Index: `(topic_id, position)`.

### exercises

| Column | Type | Rules |
| --- | --- | --- |
| id | bigint identity | PK |
| lesson_id | bigint | FK lessons.id, not null |
| key | varchar(60) | not null, unique together with lesson_id |
| position | integer | not null |
| type | varchar(20) | not null, CHECK in (`fill_blank`, `multiple_choice`) |
| prompt_md | text | not null. For fill_blank it contains exactly one `{{blank}}` |
| explanation_md | text | not null, shown after every attempt |
| archived_at | timestamptz | null |

Why varchar with CHECK and not a PostgreSQL ENUM: adding a value to a native enum needs a
special migration, a CHECK constraint is a plain drop and create. See D-007.

### accepted_answers

| Column | Type | Rules |
| --- | --- | --- |
| id | bigint identity | PK |
| exercise_id | bigint | FK exercises.id, not null |
| value | varchar(200) | not null, unique together with exercise_id |

Only for `fill_blank`. Replaced as a set by the importer (no attempt references it).

### choices

| Column | Type | Rules |
| --- | --- | --- |
| id | bigint identity | PK |
| exercise_id | bigint | FK exercises.id, not null |
| key | varchar(20) | not null, unique together with exercise_id |
| position | integer | not null |
| text_md | text | not null |
| is_correct | boolean | not null |
| archived_at | timestamptz | null |

Partial unique index: at most one active correct choice per exercise.

```sql
CREATE UNIQUE INDEX uq_choices_one_correct
  ON choices (exercise_id)
  WHERE is_correct AND archived_at IS NULL;
```

In SQLAlchemy: `Index("uq_choices_one_correct", "exercise_id", unique=True,
postgresql_where=text("is_correct AND archived_at IS NULL"))`. Confirm in the SQLAlchemy
PostgreSQL dialect docs ("Partial Indexes") before writing it. "At least one correct
choice" cannot be a simple constraint, so the importer validates it.

### users

| Column | Type | Rules |
| --- | --- | --- |
| id | bigint identity | PK |
| email | varchar(254) | unique, not null |
| display_name | varchar(80) | not null |
| password_hash | varchar(255) | null until the authentication phase |
| created_at | timestamptz | not null |

One local user is created by a data migration or a seed command in phase 3.

### attempts

| Column | Type | Rules |
| --- | --- | --- |
| id | bigint identity | PK |
| user_id | bigint | FK users.id, not null |
| exercise_id | bigint | FK exercises.id, not null |
| submitted_answer | varchar(200) | null |
| choice_id | bigint | FK choices.id, null |
| is_correct | boolean | not null, result at submission time |
| attempted_at | timestamptz | not null, default now() |

CHECK `ck_attempts_one_answer`: exactly one of `submitted_answer` and `choice_id` is not
null: `(submitted_answer IS NULL) <> (choice_id IS NULL)`.

Index: `(user_id, exercise_id)` for progress queries, `(user_id, attempted_at)` for
statistics.

Insert only. No update or delete path exists in the code.

## 4. Derived progress

Not stored. Computed from attempts and active content.

- Exercise solved: the user has at least one attempt with `is_correct = true`.
- Lesson complete: every active exercise of the lesson is solved.
- Topic progress: completed active lessons divided by active lessons.
- Accuracy: correct attempts divided by all attempts.

Why derived: a stored counter can drift from the real attempts, and content can be archived
after the fact. Recomputing is cheap at this data size. See D-008.

## 5. Foreign keys and deletes

All foreign keys use the default `NO ACTION`. Nothing cascades, because content is archived,
not deleted, and attempts are history.

## 6. Migrations

- `alembic revision --autogenerate -m "<message>"`, then read the generated file before
  applying it. Autogenerate does not detect everything (for example some changes to CHECK
  constraints), so compare it with this document.
- Never edit a migration that was already applied to any database. Write a new one.
- The test database is brought to `head` by the test setup.
- Every migration must be reversible (`downgrade` implemented) unless documented here.
