# Content format

Lessons are content as code: plain files in `content/`, versioned in Git, loaded into
PostgreSQL by an idempotent import command. The database is a copy of the files, never
the other way round.

## 1. Folder layout

```text
content/
  python-basics/                 topic folder, name = topic slug
    _topic.toml                  topic metadata
    001-variables.md             one lesson per file
    002-lists.md
  sqlalchemy/
    _topic.toml
    001-session-lifecycle.md
```

The numeric prefix keeps files sorted in the editor. The real order is the `position`
field, not the file name.

## 2. Topic file (`_topic.toml`)

```toml
slug = "python-basics"
title = "Fundamentos de Python"
description = "Variáveis, tipos e coleções."
position = 1
```

## 3. Lesson file

TOML front matter between `+++` lines, then the lesson body in markdown (PT-PT).
TOML is chosen because Python reads it with the standard library (`tomllib`, Python 3.11+),
so no extra dependency is needed. See D-010.

```markdown
+++
slug = "python-len"
title = "Saber o tamanho de uma coleção"
difficulty = 1
position = 3
source_ref = "lessons.md 2026-12-20 #4"

[[exercises]]
key = "len-fill"
type = "fill_blank"
prompt = "Para saber quantos elementos tem a lista `nums`, escreves `{{blank}}(nums)`."
answers = ["len"]
explanation = "`len()` é uma função built-in. Não é um método da lista, por isso não existe `nums.len()`."

[[exercises]]
key = "len-choice"
type = "multiple_choice"
prompt = "Qual destas linhas devolve o número de chaves do dicionário `d`?"
explanation = "`len(d)` conta as chaves. `d.count()` não existe em dicionários."

  [[exercises.choices]]
  key = "a"
  text = "`len(d)`"
  correct = true

  [[exercises.choices]]
  key = "b"
  text = "`d.count()`"
  correct = false
+++

Texto da lição em markdown...
```

## 4. Field rules

| Field | Rule |
| --- | --- |
| `slug` | lowercase letters, digits and `-`. Unique across all lessons. Never changes after the first import |
| `difficulty` | 1, 2 or 3 |
| `position` | integer, unique inside the topic |
| `source_ref` | optional, free text pointing to the gotcha or chat that produced the lesson |
| `exercises` | at least one |
| `exercises.key` | unique inside the lesson. Never changes after the first import |
| `type` | `fill_blank` or `multiple_choice` |
| `prompt` | for `fill_blank`, exactly one `{{blank}}` |
| `answers` | `fill_blank` only, at least one, compared after stripping whitespace, case sensitive |
| `choices` | `multiple_choice` only, at least two, keys unique, exactly one `correct = true` |
| `explanation` | required, always shown after an attempt |

Why slugs and keys must not change: attempts point to exercise ids, and the importer finds
the existing row by slug and key. Renaming a key creates a new exercise and archives the old
one, so the history of the old one stays but no longer counts for the lesson.

## 5. Import command

`python -m app.importer` (run inside `Backend/`).

1. Read every topic folder and lesson file under `CONTENT_DIR`.
2. Validate everything before writing anything. Any error stops the import and lists every
   problem with file name and field. Nothing is written.
3. In one transaction:
   - Upsert topics by `slug`.
   - For each lesson: if `content_hash` is unchanged and the lesson is active, skip it.
     Otherwise upsert by `slug`, then upsert exercises by `(lesson_id, key)`, replace
     accepted answers, upsert choices by `(exercise_id, key)`.
   - Anything in the database that is no longer in the files gets `archived_at = now()`.
     A row that reappears in the files gets `archived_at = NULL` again.
4. Print a summary: created, updated, unchanged, archived, per table.

Idempotent means: running it twice with the same files changes nothing the second time.
This is a required test.

Rows are never hard deleted (D-009).

## 6. Where lessons come from

1. While building, a gotcha is written in `.claude/tasks/lessons.md` (date, title,
   explanation, PT-PT).
2. Claude proposes a lesson file from one or more gotchas, with `source_ref` pointing back.
3. Leandro reviews it, the file is committed, the importer loads it.
