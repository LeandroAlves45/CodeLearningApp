# Architecture

## 1. Repository layout

```text
CodeLearning/
  .claude/                 Claude Code context (this documentation, skills, hooks)
  .github/                 Copilot instructions and prompts
  .vscode/                 Editor settings, tasks, debug configs
  Backend/
    app/
      main.py              FastAPI app factory, router registration, exception handlers, CORS
      core/
        config.py          Settings read from environment variables
        database.py        Engine, session factory, get_db dependency, declarative Base
        errors.py          Domain error classes
        current_user.py    get_current_user dependency (seeded local user until auth phase)
      model/               SQLAlchemy ORM models, one module per aggregate
      dto/                 Pydantic request and response models
      repository/          Query code, one module per aggregate
      service/             Business rules, one module per use case area
      router/              FastAPI routers, one module per resource
      importer/            Content import command (python -m app.importer)
    migrations/            Alembic environment and versions
    tests/
      conftest.py          Test database, session and client fixtures
      unit/                Pure logic tests (no database)
      integration/         Repository, service and API tests against PostgreSQL
    alembic.ini
    pyproject.toml         Ruff and pytest configuration
    requirements.txt       Runtime dependencies (pinned once the stack works)
    requirements-dev.txt   Test and lint dependencies
  content/                 Lesson source files (see CONTENT_FORMAT.md)
  Frontend/                Angular app, empty until the frontend phase
  docker/
    initdb/                SQL run once by the postgres image on an empty volume
                           (creates codelearning_test)
  compose.yml              PostgreSQL service (D-021)
  .env.example             Variables the app and Docker need, without real values
```

`Backend/` is the working directory for Python commands. The app package is `app`, so the
ASGI path is `app.main:app`.

## 2. Layers

| Layer | Knows about | Must not |
| --- | --- | --- |
| router | dto, service, FastAPI dependencies | build queries, hold business rules, catch domain errors |
| service | repository, model, dto, errors | import FastAPI, return HTTP status codes |
| repository | model, SQLAlchemy Session | apply business rules, commit on its own initiative |
| model | SQLAlchemy | import anything from the other layers |
| dto | Pydantic | import models |

Why this split: each layer can be tested on its own, and a change in one place (for example
moving from the seeded user to real authentication) touches one module instead of many.

### Transactions

One request means one `Session` from `get_db`. The service decides when to commit. A
repository only adds, flushes or queries. If a service raises, the session is rolled back
by the dependency cleanup.

### Sync, not async

The database layer is sync (SQLAlchemy `Session`, psycopg sync driver). Path operations are
declared with `def`. FastAPI runs `def` path operations in a thread pool, so a blocking
database call does not block the event loop. Declaring them `async def` while calling sync
database code would block the event loop. See DECISIONS D-004.

## 3. Error handling

`app/core/errors.py` defines domain errors. Services raise them. `main.py` registers one
exception handler per class.

| Error | HTTP | When |
| --- | --- | --- |
| `NotFoundError` | 404 | Topic, lesson or exercise does not exist |
| `ArchivedContentError` | 409 | Attempt on an archived exercise |
| `AnswerShapeError` | 422 | `answer` sent to a multiple choice exercise, or `choice_id` sent to a fill in the blank exercise, or a `choice_id` that belongs to another exercise |

Error body shape (same for all domain errors):

```json
{ "error": "not_found", "detail": "Lesson 'python-variables' does not exist." }
```

`GET /health` is the exception: it reports database failure as data, returning 503 with
`{"status": "degraded", "database": "unavailable"}` (PRD FR-1). It follows the same layers:
`router/health.py` sets the status code, `service/health_service.py` turns
`sqlalchemy.exc.OperationalError` into the degraded result, and
`repository/health_repository.py` runs `SELECT 1`.

Request validation errors stay with FastAPI's default 422 format. Messages in `detail`
are in English.

## 4. Current user

Until the authentication phase there is one seeded user. `get_current_user` returns it.
Every endpoint that needs a user depends on `get_current_user`, so replacing its body with
real authentication later does not change routers or services.

## 5. Endpoints

Base prefix: `/api/v1`, except `/health`.

| Phase | Method and path | Purpose | Response DTO |
| --- | --- | --- | --- |
| 1 | `GET /health` | Liveness and database check | `HealthOut` |
| 2 | `GET /api/v1/topics` | List active topics | `list[TopicOut]` |
| 2 | `GET /api/v1/topics/{topic_slug}/lessons` | Active lessons of a topic, ordered | `list[LessonSummaryOut]` |
| 2 | `GET /api/v1/lessons/{lesson_slug}` | Lesson body and active exercises, without answers | `LessonDetailOut` |
| 3 | `POST /api/v1/exercises/{exercise_id}/attempts` | Submit an answer | `AttemptResultOut` (201) |
| 4 | `GET /api/v1/progress` | Progress per topic for the current user | `list[TopicProgressOut]` |
| 4 | `GET /api/v1/progress/lessons/{lesson_slug}` | Progress of one lesson | `LessonProgressOut` |
| 4 | `GET /api/v1/stats` | Accuracy and activity statistics | `StatsOut` |

Phase 5 (unlocking) adds a `locked` flag to `LessonSummaryOut`. The authentication phase
adds its own endpoints and is designed in that phase.

### Attempt request

```json
{ "answer": "len" }
```
or
```json
{ "choice_id": 42 }
```

Exactly one field. Which one is valid depends on the exercise type (checked in the service,
`AnswerShapeError` otherwise).

### Attempt response

```json
{
  "attempt_id": 7,
  "is_correct": false,
  "explanation_md": "...",
  "correct_answer": "len",
  "correct_choice_id": null
}
```

The correct answer is revealed after every attempt, because the goal is learning, not
testing. Exercises are returned without answers in `LessonDetailOut` so the client cannot
read them before answering.

## 6. Answer checking

- Fill in the blank: strip leading and trailing whitespace, then exact, case sensitive
  comparison against each accepted answer. Code is case sensitive, so `Len` is wrong.
- Multiple choice: the chosen choice must belong to the exercise. Correct means
  `is_correct` on that choice.
- `attempts.is_correct` stores the result at submission time. A later content change does
  not rewrite history.

## 7. Configuration

Read from environment variables in `app/core/config.py`:

| Variable | Example | Used by |
| --- | --- | --- |
| `DATABASE_URL` | `postgresql+psycopg://codelearning:<password>@localhost:5432/codelearning` | app, Alembic |
| `TEST_DATABASE_URL` | `postgresql+psycopg://codelearning:<password>@localhost:5432/codelearning_test` | tests |
| `CONTENT_DIR` | `../content` | importer |
| `CORS_ORIGINS` | `http://localhost:4200` | app (frontend phase) |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | | Docker only |
| `POSTGRES_PORT` | `5433` | Docker only, host port (D-020) |

`.env` lives in the repository root and is read by `pydantic-settings` through
`get_settings()` (DECISIONS D-012). Real environment variables override `.env`.
`CONTENT_DIR` and `CORS_ORIGINS` become `Settings` fields only in the phase that uses them.

## 8. CORS

Added in the frontend phase. Only the origins in `CORS_ORIGINS`. The Angular dev server
usually runs on port 4200 (to verify with the Angular CLI version used then).
