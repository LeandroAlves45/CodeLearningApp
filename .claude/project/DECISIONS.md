# Decision log

Format per entry: context, decision, consequences, status. Never rewrite an accepted entry.
If a decision changes, add a new entry that supersedes the old one.

## D-001 Backend stack

- Context: the goal is learning Python before an internship that uses Python.
- Decision: Python 3.14, FastAPI, Pydantic 2, Uvicorn, pytest, httpx.
- Consequences: every library must support Python 3.14. Verified in December 2026 with
  `pip download --only-binary` for win_amd64 cp314 wheels.
- Status: accepted.

## D-002 PostgreSQL in Docker, not SQLite

- Context: the previous study project used SQLite. The internship and most real systems
  use a server database.
- Decision: PostgreSQL in Docker (`postgres:18`). Tests also run against PostgreSQL.
- Consequences: Docker Desktop must be running for integration tests. Features such as
  partial unique indexes and `timestamptz` behave like production. To verify: whether a
  newer PostgreSQL major exists (postgresql.org/support/versioning).
- Status: accepted.

## D-003 SQLAlchemy 2.1 with psycopg 3

- Context: SQLAlchemy 2.1 is the current GA series and the default on `pip install`.
- Decision: SQLAlchemy 2.1 series, driver psycopg 3 (`psycopg[binary]`, URL prefix
  `postgresql+psycopg`). Alembic 1.18 or later (explicit 2.1 support).
- Consequences: 2.1 does not install greenlet by default, which only matters for async.
  Fallback if a blocker appears: SQLAlchemy 2.0.
- Status: accepted.

## D-004 Sync, not async

- Context: async exists in SQLAlchemy 2.0 and 2.1. Moving later is a real refactor across
  repository, service, router and tests.
- Decision: sync Session and `def` path operations.
- Consequences: simpler code and tests. The traffic of a single user does not need async.
- Status: accepted.

## D-005 Layers router, service, repository, model, dto

- Context: same layers as the previous FastAPI study project, already known.
- Decision: keep them. Services raise domain errors, handlers map them to HTTP.
- Status: accepted.

## D-006 Ruff only, Google docstrings

- Context: Ruff and Pylint both require docstrings (Ruff D1xx rules, Pylint C0114 to C0116).
  Neither requires "why" comments. Ruff includes many Pylint derived rules (PL).
- Decision: Ruff for lint and format. `[tool.ruff.lint.pydocstyle] convention = "google"`.
  Line length 88 (Ruff default). Proposed rule set: `E`, `W`, `F`, `I`, `N`, `D`, `ANN`,
  `B`, `UP`, `SIM`, `ERA`, `PL`. To confirm when writing `pyproject.toml` in phase 1.
  Set `[tool.ruff.lint.isort] known-first-party = ["app"]`: without it Ruff (0.17.7,
  tested Dec 2026) may sort `app` imports together with third party ones (`I001`).
- Consequences: one tool, one config. `ERA` flags commented out code, so pseudocode steps
  in blueprints are written in natural language, not as code in comments.
- Status: accepted. Rule set confirmed in phase 1 (2026-12-16) with Ruff 0.17.7 on the
  phase 1 code: no rule removed. `PLR2004` (magic value) ignored only in `tests/**`,
  because status codes such as 200 and 503 are the clearest assertion.

## D-007 Exercise type as varchar with CHECK

- Decision: `exercises.type varchar(20)` with CHECK, not a PostgreSQL ENUM.
- Consequences: adding a type is a plain constraint change in a migration.
- Status: accepted.

## D-008 Progress is derived

- Decision: progress, completion and accuracy are computed from attempts.
- Rule: a lesson is complete when every active exercise has at least one correct attempt.
- Consequences: no counter to keep in sync. Archiving content changes progress
  automatically.
- Status: accepted.

## D-009 Content is archived, never deleted

- Decision: the importer sets `archived_at` on content that disappears from the files.
  Attempts are insert only.
- Consequences: history is never lost. Queries for active content must filter
  `archived_at IS NULL`.
- Status: accepted.

## D-010 Lessons as files with TOML front matter

- Context: lessons are written by Claude from gotchas and reviewed by Leandro. They should
  be diffable and versioned.
- Decision: markdown files in `content/` with TOML front matter, parsed with `tomllib`
  from the standard library. Idempotent importer.
- Consequences: no authoring UI. No YAML dependency.
- Status: accepted.

## D-011 Seeded local user until the authentication phase

- Decision: one user row, returned by `get_current_user`. `password_hash` nullable.
- Consequences: authentication later replaces one dependency. Library choice for password
  hashing and tokens is made in that phase, after research.
- Status: accepted.

## D-012 How configuration is loaded

- Context: the app reads `DATABASE_URL` and others from the environment. On Windows,
  running Uvicorn from a terminal does not load `.env` by itself.
- Options: `pydantic-settings` (separate package, reads `.env`), or `os.environ` with a
  small loader, or setting variables in the VS Code launch config.
- Decision (phase 1, 2026-12-16): `pydantic-settings` 2.16. A `Settings(BaseSettings)` class
  in `app/core/config.py` with typed fields, read through `get_settings()` decorated with
  `functools.lru_cache`. `env_file` is an absolute path built from `__file__` (repository
  root `.env`), with `extra="ignore"`.
- Reasons: typed validation at startup with a clear error when a variable is missing; it
  reads `.env` without a hand written loader; it is the approach in the FastAPI "Settings
  and Environment Variables" page. A relative `env_file` is resolved against the current
  working directory (pydantic-settings docs), and uvicorn, pytest and Alembic run from
  `Backend/` while `.env` lives in the root, so the path is absolute. The default `extra`
  is `forbid`, which raises on dotenv keys that are not fields; the shared `.env` also
  holds `POSTGRES_*` for Docker, so `extra="ignore"`. Real environment variables take
  priority over `.env` (pydantic-settings docs).
- Consequences: new dependency `pydantic-settings` (brings `python-dotenv`). Adding a
  variable means adding a typed field.
- Status: accepted.

## D-013 Extended pseudocode blueprints, manual implementation

- Decision: Claude Code delivers one blueprint per target file following
  `.claude/memory/Patterns/blueprints_pseudocodigo_por_ficheiro.md`. Leandro writes the code.
- Status: accepted.

## D-014 Out of scope for now

Redis, running user code (Pyodide, Judge0, Piston), async, an authoring UI for lessons,
more than one blank per exercise, more than one topic per lesson.

## D-015 Validate in a sandbox, then write the blueprint

- Context: a blueprint written without running anything can describe code that does not work.
- Decision: Claude Code first validates the code in `sandbox/`, then writes the extended
  pseudocode blueprint in `blueprints-docs/`. D-013 still applies: the blueprint has no real
  code and Leandro writes the implementation.
- Consequences: both folders are ignored by Git. Sandbox code is throwaway and is never
  copied into `Backend/`.
- Status: accepted.

## D-016 Docstrings and comments in European Portuguese

- Context: the project documents asked for English. Leandro wants to read the explanations
  in the code in his own language.
- Decision: docstrings and code comments are written in European Portuguese, including the
  numbered steps of blueprints. Identifiers, file names, test names, error messages and
  technical documentation stay in English. Google section headers (`Args:`, `Returns:`,
  `Raises:`) stay as they are, because Ruff reads them.
- Consequences: supersedes the language rule for docstrings and comments used until now.
  Source files are UTF-8.
- Status: accepted.

## D-017 MoSCoW priorities before the internship

- Context: 5 to 10 hours per week until the internship in January 2027, which uses FastAPI
  and SQL.
- Decision: Must is phases 1 to 3. Should is phase 4. Could is phases 5 to 7, including
  the Angular frontend. Details in `docs_about_app/TRD.md`.
- Consequences: nothing from Could starts before every Must is done. Phase order stays.
- Status: accepted.

## D-018 Configuration files are delivered complete

- Context: D-013 says blueprints contain no real code. The pattern only covers Python.
  Configuration files (`docker-compose.yml`, SQL init scripts, `.env.example`,
  requirements files, `pyproject.toml`, `alembic.ini`) are declarative and have no logic to
  practise.
- Decision: for configuration files the blueprint contains the complete file, commented
  line by line with the reason and the official source of each choice. It is still
  validated in `sandbox/` first (D-015). Decided by Leandro on 2026-12-16.
- Consequences: exception to D-013 for configuration files only. Python files keep the
  extended pseudocode blueprint.
- Status: accepted.

## D-019 httpx2 instead of httpx for the test client

- Context: FastAPI 0.168.1 installs Starlette 1.10.0. Its `starlette/testclient.py` imports
  `httpx2` first and, when only `httpx` is installed, emits `StarletteDeprecationWarning`:
  "Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead."
  (seen in the sandbox on 2026-12-16).
- Decision: `httpx2==2.18.1` in `requirements-dev.txt`, not `httpx`. Package checked before
  adoption: author Tom Christie (author of httpx), maintained by Pydantic Services,
  source github.com/pydantic/httpx2, BSD-3-Clause.
- Consequences: supersedes the `httpx` part of D-001. Tests keep importing
  `fastapi.testclient.TestClient`, so test code does not change.
- Status: accepted.

## D-020 PostgreSQL host port configurable, bound to localhost

- Context: Leandro's PC already runs a native PostgreSQL on port 5432 (seen on 2026-12-16).
  Publishing the container on the same port fails.
- Decision: the compose file (`compose.yml`, D-021) publishes `127.0.0.1:${POSTGRES_PORT:-5432}:5432`. The
  `.env` sets `POSTGRES_PORT` and the same port goes into `DATABASE_URL` and
  `TEST_DATABASE_URL`. Binding to `127.0.0.1` keeps the database off the local network.
- Consequences: on this PC use 5433 (or stop the native service). Inside the container the
  port is always 5432.
- Status: accepted.

## D-021 Compose file named compose.yml

- Context: the docs said `docker-compose.yml`. Leandro created `compose.yml` in Phase 1.
  Docker Compose reads both names and `compose.yml` is the preferred one in the Compose
  documentation.
- Decision: keep `compose.yml` in the repository root. Docs refer to this name. Decided on
  2026-12-17.
- Consequences: the permission rule `Edit(**/docker-compose*.yml)` in the Claude settings no
  longer matches the file. Leandro decides whether to add `Edit(**/compose*.yml)`.
- Status: accepted.
