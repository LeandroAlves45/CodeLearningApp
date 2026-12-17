---
name: testing
description: Testes pytest do CodeLearning. Usar ao desenhar, escrever ou rever testes de service, repository, API ou importer, e ao decidir o que testar.
---

# Testes

pytest e httpx2 em `Backend/tests/`.

| Pasta | O que testa | Base de dados |
| --- | --- | --- |
| `unit/` | Lógica pura | Nenhuma |
| `integration/` | Repository, service e API | PostgreSQL de teste (`TEST_DATABASE_URL`) |

Fixtures partilhadas em `conftest.py`. Nunca SQLite (D-002).

## Regras

- Um comportamento por teste. Nome `test_<behaviour>_<condition>` em inglês.
- Docstring em PT-PT com o comportamento. Blocos Arrange, Act, Assert.
- Testar o observável: status HTTP, corpo da resposta, linhas na base de dados.
- Cada teste deixa a base como a encontrou.
- Sem `time.sleep` nem asserções tautológicas.
- Cada critério de aceitação do PRD tem um teste.

## Casos que se esquecem

404 recurso desconhecido, 409 exercício arquivado, 422 formato de resposta errado, resposta com espaços à volta, maiúsculas erradas, escolha de outro exercício, importer corrido duas vezes, conteúdo arquivado escondido, respostas nunca expostas antes do attempt.

## Comandos

Dentro de `Backend/`:

```powershell
pytest
pytest tests/unit
pytest -k <name> -x
pytest --lf
```

Os testes de integração precisam do contentor da base de dados a correr.
