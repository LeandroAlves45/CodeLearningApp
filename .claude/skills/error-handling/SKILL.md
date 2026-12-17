---
name: error-handling
description: Tratamento de erros no CodeLearning com erros de domínio e exception handlers do FastAPI. Usar ao desenhar ou rever services, routers ou respostas de erro.
---

# Erros

Fonte: `.claude/project/ARCHITECTURE.md`, secção 3.

## Fluxo

O service lança um erro de domínio de `app/core/errors.py`. O `main.py` regista um exception handler por classe, que o converte em HTTP. O router não tem `try/except`.

| Erro | HTTP | Quando |
| --- | --- | --- |
| `NotFoundError` | 404 | Tópico, lição ou exercício inexistente |
| `ArchivedContentError` | 409 | Attempt num exercício arquivado |
| `AnswerShapeError` | 422 | Campo errado para o tipo de exercício, ou escolha de outro exercício |

Corpo:

```json
{ "error": "not_found", "detail": "Lesson 'python-variables' does not exist." }
```

## Regras

- Services não importam FastAPI nem lançam `HTTPException`.
- `detail` em inglês, sem stack traces nem mensagens cruas da base de dados.
- Validação do pedido fica no 422 por defeito do FastAPI.
- `GET /health` é a exceção: devolve 503 com `{"status": "degraded", "database": "unavailable"}`.
- Nunca `except` vazio, nem apanhar só para voltar a lançar.
- Erro novo: atualizar a tabela do `ARCHITECTURE.md` e testar o caminho de falha.
