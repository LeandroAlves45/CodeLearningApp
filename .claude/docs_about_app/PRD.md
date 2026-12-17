# CodeLearning PRD

- Owner: Leandro Alves
- Status: draft v1, December 2026
- Related: `.claude/project/*` (technical detail), `.claude/project/DECISIONS.md`

## 1. Overview

CodeLearning is a small learning app in the style of Mimo. The user reads a short lesson
in European Portuguese and answers fill in the blank and multiple choice exercises about
code. The lessons come from real mistakes and gotchas found while building this same app.

The product is also the exercise. Building it is how Leandro practises Python, FastAPI,
SQLAlchemy, PostgreSQL, pytest and layered architecture before an internship that starts
in January 2027 and uses Python.

## 2. Problem

Notes about gotchas pile up in markdown files and are rarely reviewed again. Knowledge
read once is forgotten. Active recall (answering a question) works better than rereading.

## 3. Goals

1. Practise backend fundamentals in Python with professional habits: layers, typed code,
   docstrings, migrations, tests against a real database, lint in the quality gate.
2. Turn gotchas into short lessons with exercises, so they are reviewed by answering.
3. Track attempts and progress to see what is learned and what is not.
4. Keep every phase small enough to be implemented by hand by a junior developer with
   mentoring.

## 4. Non goals

- Many users, social features, gamification beyond simple progress.
- Running code typed by the user.
- An editor to write lessons inside the app.
- Mobile apps.
- Production deployment (may be revisited after phase 7).

## 5. Users

| User | Description |
| --- | --- |
| Learner | Leandro. Reads lessons, answers exercises, checks progress |
| Author | Claude Code proposes lesson files, Leandro reviews and commits them |

Only one learner until the authentication phase.

## 6. Product concept and working method

### 6.1 Learning loop in the app

1. Choose a topic.
2. Open the next lesson. Read the text.
3. Answer each exercise. See right or wrong, the correct answer and the explanation.
4. See progress per topic.

### 6.2 Development loop (how the app is built)

1. Claude Code, as senior developer and mentor, writes an extended pseudocode blueprint for
   one target file (pattern: `.claude/memory/Patterns/blueprints_pseudocodigo_por_ficheiro.md`).
2. Leandro implements the file by hand.
3. Ruff and pytest run. Claude reviews, pointing out problems without giving the solution.
4. Gotchas found go into `.claude/tasks/lessons.md`.
5. Claude turns gotchas into lesson files in `content/`. Leandro reviews them.

## 7. Functional requirements

Each requirement has acceptance criteria (AC) that become tests.

### FR-1 Health

`GET /health` returns status and database connectivity.
- AC1: returns 200 and `{"status": "ok", "database": "ok"}` when PostgreSQL answers.
- AC2: returns 503 when the database is unreachable.

### FR-2 Content import

`python -m app.importer` loads `content/` into PostgreSQL (format in CONTENT_FORMAT.md).
- AC1: invalid content (missing field, two correct choices, no `{{blank}}`, duplicate key)
  stops the import, lists every error with file and field, and writes nothing.
- AC2: running the import twice with the same files changes nothing the second time.
- AC3: content removed from the files is archived, never deleted.
- AC4: content that reappears is reactivated.

### FR-3 List topics

`GET /api/v1/topics`.
- AC1: returns active topics ordered by `position`.
- AC2: archived topics are not returned.

### FR-4 List lessons of a topic

`GET /api/v1/topics/{topic_slug}/lessons`.
- AC1: returns active lessons ordered by `position`, with slug, title and difficulty.
- AC2: unknown or archived topic returns 404.

### FR-5 Lesson detail

`GET /api/v1/lessons/{lesson_slug}`.
- AC1: returns body and active exercises ordered by `position`.
- AC2: never includes accepted answers or `is_correct` of choices.
- AC3: unknown or archived lesson returns 404.

### FR-6 Submit an attempt

`POST /api/v1/exercises/{exercise_id}/attempts`.
- AC1: fill in the blank answer is correct when, after stripping surrounding whitespace, it
  equals one accepted answer, case sensitive.
- AC2: multiple choice is correct when the chosen choice belongs to the exercise and is
  marked correct.
- AC3: response includes `is_correct`, the explanation and the correct answer.
- AC4: the attempt is stored with the result at submission time. Attempts are never
  updated or deleted.
- AC5: wrong answer shape for the exercise type, or a choice from another exercise,
  returns 422.
- AC6: archived exercise returns 409. Unknown exercise returns 404.

### FR-7 Progress

`GET /api/v1/progress` and `GET /api/v1/progress/lessons/{lesson_slug}`.
- AC1: a lesson is complete when every active exercise has at least one correct attempt.
- AC2: topic progress is completed active lessons over active lessons.
- AC3: archiving an exercise updates progress without any data migration.

### FR-8 Statistics

`GET /api/v1/stats`.
- AC1: overall accuracy, attempts per day, the exercises with most wrong attempts.
- AC2: first implemented in plain Python, then with pandas, same tests pass.

### FR-9 Levels and unlocking (phase 5)

- AC1: lessons expose `locked`. Exact rule decided at the start of the phase.

### FR-10 Authentication (phase 6)

- AC1: registration and login replace the seeded user. Passwords are stored only as
  hashes. Details decided after research in that phase.

### FR-11 Frontend (phase 7)

- AC1: an Angular app covers the learning loop in 6.1 using the API.

## 8. Content requirements

- Lessons and exercises in European Portuguese. Code inside them stays as code.
- Each lesson: one idea, short text, at least one exercise, an explanation per exercise.
- Difficulty 1 to 3. Topics follow the stack used in this project at first: Python,
  FastAPI, SQLAlchemy, PostgreSQL, pytest, Alembic, Git.
- Every lesson created from a gotcha keeps `source_ref`.
- Facts in lessons must be checked against official documentation before commit.

## 9. Non functional requirements

| Area | Requirement |
| --- | --- |
| Code quality | Ruff check and format pass. Google style docstrings and full type annotations on public code |
| Tests | pytest. Integration tests against a separate PostgreSQL test database. Every acceptance criterion has a test |
| Architecture | router, service, repository, model, dto. Rules in ARCHITECTURE.md |
| Data integrity | Constraints in the database, not only in Python (unique keys, CHECK, partial unique index, foreign keys) |
| Security | No secrets in Git. `.env` ignored, `.env.example` maintained. Parameterised queries only (ORM). Input validated by Pydantic |
| Reproducibility | Database in Docker. Pinned dependency versions once the stack works |
| Language | Code and technical docs in English. Docstrings, comments and lessons in PT-PT (D-016) |

## 10. Stack

| Component | Choice | Version notes |
| --- | --- | --- |
| Language | Python | 3.14 |
| Web | FastAPI, Pydantic 2, Uvicorn | checked Dec 2026: FastAPI 0.168.1, Pydantic 2.14.4, Uvicorn 0.57.0 |
| ORM | SQLAlchemy | 2.1 series (2.1.10 checked), sync |
| Driver | psycopg 3, binary extra | 3.3.10 checked |
| Migrations | Alembic | 1.20.1 checked |
| Database | PostgreSQL | Docker image `postgres:18` |
| Tests | pytest, httpx2 | 9.2.0 and 2.18.1 checked (D-019) |
| Lint | Ruff | version pinned in phase 1 |
| Data | pandas | phase 4 only, 3.1.2 checked |
| Frontend | Angular | phase 7, version checked then |

Exact versions are pinned in `requirements*.txt` once phase 1 works.

## 11. Out of scope

See DECISIONS D-014.

## 12. Phases

See `.claude/project/ROADMAP.md` for the definition of done of each phase.

## 13. Risks

| Risk | Mitigation |
| --- | --- |
| Few lessons at the start, because gotchas arrive slowly | Accept it. Claude may also propose lessons on fundamentals used in the current phase |
| Lessons with wrong facts | Check against official docs before commit. `source_ref` keeps traceability |
| Scope creep (auth, frontend too early) | Phases in order. A phase starts only when the previous one is done |
| Old project files misleading Claude Code | `.claude` cleaned in phase 0. Skills and hooks reviewed by Claude Code |
| Library behaviour assumed, not checked | Anything uncertain is marked "to verify" and checked before use |

## 14. Open questions

1. How `.env` is loaded by the app (D-012).
2. Final Ruff rule set (D-006).
3. Unlock rule for phase 5.
4. Authentication libraries for phase 6.
5. Whether the app is ever deployed.

## Appendix A. What Claude Code must adapt in `.claude`

Phase 0 already did: replaced `CLAUDE.md` and `project/*`, wrote this PRD, rewrote the
blueprint pattern and the `graphify-pseudocode` skill, removed PT Manager memory, sessions,
tasks and project leftovers.

Still to do by Claude Code, then reviewed by Leandro:

1. `settings.json`: permissions allow `dotnet` and `npm` commands and deny edits under
   `src/Infrastructure/Migrations`. Replace with Python equivalents (`ruff`, `pytest`,
   `alembic`, `uvicorn`, `python -m app.importer`, `docker compose`) and deny editing
   applied migrations under `Backend/migrations/versions` only after review. Check every
   hook entry still points to a script that makes sense here.
2. `hooks/`: `build-typecheck-on-edit.sh` and `format-on-save.sh` are probably .NET or
   frontend oriented (not reviewed). Adapt to `ruff format` and `ruff check` on edited
   `.py` files. `session-start.sh` and `context-recovery-ADJUSTED.sh` must read this
   project's files. `protect-files-ADJUSTED.sh` must protect `.env` and applied migrations.
3. `launch.json` in `.claude`: points to `dotnet` and `npm` projects that do not exist here.
4. `agents/`: remove the PT Manager specific ones (`pt-architect`, `pt-coordinator`,
   `pt-product-analyst`). Review the rest for C# or React assumptions.
5. `skills/`: keep and adapt `graphify-pseudocode` (done), `code-review-leandro`, `testing`
   (to pytest), `database-migrations` (to Alembic), `debug-fix`, `error-handling`,
   `security`, `brainstorming`. Leandro decides on the PT Manager specific and frontend
   ones (`ponytail-ptmanager`, `impeccable-ptmanager`, `obsidian-ptmanager`,
   `prompt-ptmanager`, `sprint-context`, `payment-*`, `shadcn`,
   `postgres-ef-core-best-practices`, `blueprints-codigo-real`). Only skill names were
   checked, not contents, except `graphify-pseudocode` and `blueprints-codigo-real`.
6. `skills/graphify-pseudocode/scripts/` and its `README.md` still describe the C#
   generator. Rewrite or remove.
