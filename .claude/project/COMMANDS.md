# Commands

All Python commands run inside `Backend/` with the virtual environment active.
Shell examples are PowerShell on Windows.

## 1. First setup

```powershell
cd Backend
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt -r requirements-dev.txt
```

Copy `.env.example` to `.env` in the repository root and fill the values. `.env` is never
committed.

## 2. Database (Docker)

Run from the repository root.

```powershell
docker compose up -d db        # start PostgreSQL
docker compose ps              # check it is healthy
docker compose logs -f db      # follow logs
docker compose down            # stop, keep data
docker compose down -v         # stop and delete the data volume (destroys local data)
```

`postgres:18` changed the image `VOLUME` to `/var/lib/postgresql` (data in
`/var/lib/postgresql/18/docker`), so the named volume is mounted there, not on
`/var/lib/postgresql/data` (Docker Hub image page, checked 2026-12-16).

The host port comes from `POSTGRES_PORT` in `.env` (D-020). Use 5433 when a native
PostgreSQL already listens on 5432.

The test database (`codelearning_test`) is created by an init script mounted in
`/docker-entrypoint-initdb.d/`. Init scripts only run when the data volume is empty.

## 3. Run the API

```powershell
uvicorn app.main:app --reload
```

Interactive docs: http://localhost:8000/docs

## 4. Migrations (Alembic)

Every new revision is cleaned by Ruff through the `post_write_hooks` in `alembic.ini`
(`ruff check --fix`, then `ruff format`). Write the message without a final period: the
template adds it.

```powershell
alembic revision -m "initial empty revision"                 # empty revision (phase 1)
alembic revision --autogenerate -m "create content tables"   # read the file before applying
alembic upgrade head
alembic downgrade -1
alembic current
alembic history
```

## 5. Import content

```powershell
python -m app.importer
```

## 6. Tests

```powershell
pytest                       # all tests
pytest tests/unit            # no database needed
pytest -k attempts -x        # filter by name, stop at first failure
pytest --lf                  # only the tests that failed last time
```

Integration tests need the database container running and `TEST_DATABASE_URL` in `.env`.

## 7. Lint and format (Ruff)

```powershell
ruff check .                 # lint
ruff check . --fix           # apply safe fixes
ruff format .                # format
ruff format --check .        # check formatting only (quality gate)
```

To validate a blueprint skeleton before the bodies exist, see the lint contract section in
`.claude/memory/Patterns/blueprints_pseudocodigo_por_ficheiro.md`.

## 8. Dependencies

```powershell
pip index versions <package>   # see available versions
pip freeze                     # current versions, used to pin requirements once things work
```
