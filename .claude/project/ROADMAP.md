# Roadmap

Status values: `not started`, `in progress`, `done`. Update the status when a phase ends.
A phase is done only when its definition of done is fully met.

| Phase | Name | Status |
| --- | --- | --- |
| 0 | Project setup and documentation | done |
| 1 | Environment and health | done |
| 2 | Content model and read API | not started |
| 3 | Attempts | not started |
| 4 | Progress and statistics | not started |
| 5 | Levels and unlocking | not started |
| 6 | Authentication | not started |
| 7 | Minimal Angular frontend | not started |

## Phase 0: Project setup and documentation

- PRD, architecture, database, content format, commands and decisions written.
- `.claude`, `.github` and `.vscode` adapted to this project.
- Done when: Claude Code has adapted agents, hooks and skills, and Leandro has reviewed
  the docs.
- Done so far (December 2026): settings, hooks, agents and skills adapted. `.vscode`
  extension ids, Ruff code action keys and `debugpy` settings checked against official
  documentation. TRD written. Docs reviewed by Leandro on 2026-12-16. Phase closed.
- Sprint breakdown: `Sprints.md`.

## Phase 1: Environment and health

- Git repository, `.gitignore`, `.editorconfig`.
- `compose.yml` with PostgreSQL, `.env.example` (D-021 for the file name).
- venv, `requirements.txt`, `requirements-dev.txt`, `pyproject.toml` (Ruff, pytest).
- `app/main.py`, `core/config.py`, `core/database.py`, `GET /health` that runs `SELECT 1`.
- Alembic initialised, empty first migration applied.
- First test: health returns 200 against the test database.
- Done when: `ruff check`, `ruff format --check` and `pytest` pass, decision D-012 closed.
- Closed on 2026-12-17: ruff check and format clean, 2 tests passed (200 and 503),
  migration `db4eab1351d9` at head, D-012 closed. Extra decisions: D-018 to D-021.

## Phase 2: Content model and read API

- Models and migration for topics, lessons, exercises, accepted_answers, choices.
- Importer with validation and idempotency. First real lessons in `content/`.
- Read endpoints for topics, lessons and lesson detail.
- Done when: importer test proves idempotency, exercises are returned without answers,
  archived content is hidden.

## Phase 3: Attempts

- users and attempts tables, seeded user, `get_current_user`.
- `POST /api/v1/exercises/{id}/attempts` with answer checking.
- Done when: tests cover correct, wrong, whitespace, case, wrong answer shape, foreign
  choice, archived exercise, unknown exercise.

## Phase 4: Progress and statistics

- Progress endpoints computed in plain Python first.
- Statistics rewritten with pandas, with the same tests passing.
- Done when: both implementations agree on the same fixtures.

## Phase 5: Levels and unlocking

- Lesson unlock rule (proposal: a lesson is unlocked when the previous lesson of the same
  topic is complete). To decide at the start of the phase and log in DECISIONS.
- Done when: `locked` is exposed and tested.

## Phase 6: Authentication

- Registration and login. Libraries researched and decided at the start of the phase.
- Replace the seeded user dependency.

## Phase 7: Minimal Angular frontend

- List topics, open a lesson, answer exercises, see progress.
- CORS configured. Angular version checked at the start of the phase.
