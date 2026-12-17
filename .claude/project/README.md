# CodeLearning project docs

This folder is the technical source of truth for CodeLearning. The product scope lives in
`../docs_about_app/PRD.md`.

| File | What it answers |
| --- | --- |
| `ARCHITECTURE.md` | Folder layout, layers, endpoints, error handling, configuration |
| `DB.md` | Tables, columns, constraints, indexes, migration rules |
| `CONTENT_FORMAT.md` | How a lesson file is written and how the importer loads it |
| `COMMANDS.md` | Everyday commands: Docker, venv, Alembic, pytest, Ruff |
| `DECISIONS.md` | Decision log with context, choice and consequences |
| `ROADMAP.md` | Phases, definition of done and current status |
| `Sprints.md` | Sprint plan, priorities and way of working |

## Rules for keeping these files true

1. A new decision gets a new entry in `DECISIONS.md` before code depends on it.
2. A new endpoint updates `ARCHITECTURE.md`.
3. A model change updates `DB.md` and ships with a new Alembic migration.
4. A finished phase updates its status in `ROADMAP.md`.
5. Anything marked "to verify" must be checked against official documentation before use.
