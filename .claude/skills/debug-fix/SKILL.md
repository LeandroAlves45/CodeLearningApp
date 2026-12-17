---
name: debug-fix
description: Encontrar e corrigir bugs no CodeLearning com reprodução, investigação e teste. Usar quando há um erro, stack trace, teste a falhar ou comportamento inesperado.
---

# Debug

O Leandro implementa à mão: guia a investigação e aponta a causa. A correção só quando ele pedir ou disser que não conseguiu.

## Passos

1. **Perceber:** esperado contra obtido. Ler o stack trace de baixo para cima. Se faltar informação, perguntar.
2. **Reproduzir:** a forma mais pequena possível, de preferência um teste pytest. Se não reproduzir, ver variáveis de ambiente, estado da base e versões.
3. **Investigar:** seguir o caminho router, service, repository, model. Formular uma hipótese ("X falha porque Y") e testá-la. Não insistir numa hipótese refutada.
4. **Corrigir:** a mudança mínima na origem do dado errado. Sem refatorar à volta e sem esconder o erro com um `try`.
5. **Verificar:** o teste passa, e falha sem a correção. Depois `ruff check .`, `ruff format --check .` e `pytest` em `Backend/`.
6. **Registar:** se for um gotcha, entrada em `.claude/tasks/lessons.md`. É matéria para uma lição.

## Regras

- Sem commit sem pedido. Nunca force push.
- Um bug que pede uma migration segue a skill `database-migrations`.
