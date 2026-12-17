---
name: graphify-pseudocode
description: Generate or review extended pseudocode blueprints for CodeLearning Python files (router, service, repository, model, dto, importer, migrations guidance and pytest tests). Use when Leandro asks for a blueprint, pseudocode, implementation guide or files.md for a feature or file. Enforces one continuous blueprint per real target file with exact path, Google docstrings, full type annotations, natural language steps, reason comments, mentor notes, tests and a Ruff lint contract.
---

# Graphify pseudocode for CodeLearning

Produce blueprints that let Leandro implement a file by hand without searching for missing
signatures, rules or steps. Do not write the implementation unless he asks.

## Language and validation

- Docstrings, comments and numbered steps inside the block are written in European
  Portuguese. Identifiers, test names and error messages stay in English (D-016).
- Validate the code in `sandbox/` first, then save the blueprint in `blueprints-docs/` (D-015).

## Preparation

1. Read `.claude/memory/Patterns/blueprints_pseudocodigo_por_ficheiro.md`. It is the
   format contract.
2. Read only the parts of `.claude/project/ARCHITECTURE.md`, `DB.md`,
   `CONTENT_FORMAT.md` and `.claude/docs_about_app/PRD.md` that the file touches.
3. Check `.claude/project/ROADMAP.md` so the blueprint belongs to the current phase.
4. Inspect the real code and `git status` before describing an existing file.
5. Verify any library API you use (FastAPI, SQLAlchemy 2.1, Pydantic 2, Alembic, pytest,
   psycopg 3) in the official documentation. If you cannot verify it, mark it
   "to verify" with the page to check.

## Output per target file

In this order:

1. Exact path from the repository root.
2. State: existing, incomplete or to create.
3. Layer and single responsibility.
4. One continuous fenced `python` block with the whole file in extended pseudocode.
5. Mentor notes in PT-PT, including the two versions of any new concept (simple and
   technical). No verification questions.
6. Tests that prove the file works (as a separate test file blueprint when needed).
7. Lint contract and commands.

## Layer rules to enforce in every blueprint

- router: parse input with DTOs, depend on `get_db` and `get_current_user`, call one service
  function, return a DTO. No queries, no try/except for domain errors. `def`, not `async def`.
- service: business rules, raises domain errors from `app/core/errors.py`, owns the commit.
  No FastAPI imports.
- repository: SQLAlchemy 2.x `select()` style queries, filters `archived_at IS NULL` for
  active content. No commit. No business rules.
- model: `Mapped[...]` and `mapped_column`, constraint names that match DB.md.
- dto: Pydantic 2 models. Response DTOs never contain answers before an attempt.
- attempts: insert only.

## Tests

- pytest. Unit tests in `tests/unit` without a database. Integration tests in
  `tests/integration` against the PostgreSQL test database.
- One behaviour per test. Docstring states the behaviour. Arrange, Act, Assert blocks.
- Cover every acceptance criterion of the PRD that the file serves, including the failure
  cases (404, 409, 422).
- Test behaviour, not private details.

## Prohibited

1. Real code in bodies without Leandro asking.
2. Commented out code as steps (Ruff `ERA001`).
3. Invented APIs or packages.
4. Blueprints for a later phase presented as ready.
5. Writing Alembic migration files by hand when autogenerate fits. Describe the model change
   and the command, then a review checklist for the generated file.

## Final check before delivery

Run the validation list at the end of the pattern file. If any item fails, fix the
blueprint before sending it.
