# Pattern: extended pseudocode blueprints per file (Python)

#pattern #documentation #pseudocode #python

## When to use

Every `.md` blueprint that guides creating, refactoring or optimising a file of
CodeLearning. Leandro implements the code by hand from the blueprint.

## What "extended pseudocode" means here

A Python file that is complete in form and incomplete in bodies.

Complete in form, exactly as the final file will be:

1. Module docstring (Google style).
2. All imports the final file needs.
3. Constants and module level names.
4. Classes with docstrings, attributes and type annotations.
5. Every function and method signature with full type annotations, including the return.
6. Google style docstrings with `Args:`, `Returns:` and `Raises:` sections.

Incomplete in bodies:

7. Each body is numbered steps written as natural language comments, in European
   Portuguese. Docstrings too. Identifiers and error messages stay in English (D-016).
8. Reason comments beside non obvious decisions explain why, not what.
9. No real statements inside bodies. A function whose body is only a docstring and comments
   is valid Python, so the skeleton parses.

Why natural language and not commented out code: Ruff rule `ERA001` flags comments that
look like code. Steps such as `# 2. Devolver 404 quando a lição não existe.` pass, steps such
as `# lesson = repo.get(slug)` do not. It also forces Leandro to translate the step into
code himself, which is the point of the exercise.

Ruff and Pylint require docstrings and (with `ANN`) annotations. They do not require
"why" comments. Those come from this pattern, not from the linters.

## Required structure per file

1. Exact path from the repository root.
2. Current state: existing, incomplete or to create.
3. Layer and single responsibility (see `.claude/project/ARCHITECTURE.md`).
4. One continuous fenced block with the whole file in extended pseudocode.
5. Mentor notes (PT-PT): concepts involved, traps, what to look up in the docs.
6. How to test it: the test cases that prove the file works.
7. Lint contract: rules the final file must pass and the commands to check it.

## Example

Path: `Backend/app/service/lesson_service.py`
State: to create
Layer: service. Business rules for reading lessons.

```python
"""Regras de negócio para ler lições e os respetivos exercícios."""

from sqlalchemy.orm import Session

from app.core.errors import NotFoundError
from app.dto.lesson import LessonDetailOut
from app.repository import lesson_repository


def get_lesson_detail(db: Session, lesson_slug: str) -> LessonDetailOut:
    """Devolve uma lição ativa com os exercícios ativos, sem respostas.

    Args:
        db: Sessão de base de dados aberta para este pedido.
        lesson_slug: Slug estável da lição.

    Returns:
        O corpo da lição e os exercícios, ordenados por posição.

    Raises:
        NotFoundError: Se a lição não existir ou estiver arquivada.
    """
    # 1. Pedir ao repository a lição ativa com este slug, com os exercícios carregados.
    # 2. Se não houver, lançar NotFoundError com o slug na mensagem.
    #    Uma lição arquivada conta como inexistente, para o cliente não a descobrir.
    # 3. Construir LessonDetailOut a partir da lição.
    #    Passar pelo DTO impede que as respostas aceites e is_correct saiam na resposta.
    # 4. Devolver o DTO.
```

Mentor notes, tests and lint contract follow the block.

## Lint contract

Final file (after implementation), inside `Backend/`:

```powershell
ruff check <path>
ruff format --check <path>
```

Skeleton (blueprint materialised before the bodies exist):

```powershell
python -m py_compile <path>
ruff check <path> --ignore F401,ARG001,ARG002
ruff format --check <path>
```

`F401` (unused import) and `ARG` (unused argument) fire until bodies use the imports and
parameters, so they are ignored only at skeleton stage. `ARG` is not in the selected rule
set today, so ignoring it is a no op kept for safety if it is added later.

Tested in December 2026 with Ruff 0.15.21 on the example above (PT-PT comments), using the
rule set in DECISIONS D-006 and `known-first-party = ["app"]`: `py_compile`,
`ruff format --check` and the lint with the ignore pass. Portuguese sentences are longer
than English ones, so watch the 88 column limit (`E501`).

## Tests in blueprints

Test files follow the same pattern. Every test has a docstring saying the behaviour it
proves and three commented blocks: Arrange, Act, Assert, each with natural language steps.
Never list test names alone.

## Forbidden

1. Signatures in one block and bodies in another section.
2. Rules listed apart from the function that applies them.
3. Test names without Arrange, Act and Assert.
4. Generic paths that leave the destination undecided.
5. Code statements inside bodies (unless Leandro asked for real code).
6. Invented libraries, functions or parameters. Anything not verified is marked
   "to verify" with the documentation page to check.
7. One huge document with dozens of files and no index.

## Large deliveries

1. Short index first, with dependency order.
2. One blueprint per file, in implementation order (model, repository, service, dto,
   router, tests is a common order, adapt to the feature).
3. Do not repeat pseudocode between the index and the blueprints.

## Preserving existing work

1. Read the real file and `git status` before writing a blueprint for an existing file.
2. Mark the differences between current code and target.
3. Never call a file implemented when it is empty or incomplete.

## Validation before delivering a blueprint

1. Every path exists or is explicitly "to create", and matches ARCHITECTURE.md.
2. Every import refers to a module that exists or is created in the same delivery.
3. Signatures match between caller and callee (router to service to repository).
4. Every acceptance criterion from the PRD that the file serves appears as a step or a test.
5. Constraint and index names match the expression they enforce (DB.md).
6. Commands in the lint contract can run in the current state of the repository.
