---
name: database-migrations
description: Migrations Alembic para PostgreSQL no CodeLearning. Usar sempre que um modelo SQLAlchemy muda ou há uma migration para criar, rever ou aplicar.
---

# Migrations Alembic

Fonte do modelo: `.claude/project/DB.md`. Migrations em `Backend/migrations/versions/`.

## Fluxo

Dentro de `Backend/`, com o contentor a correr:

```powershell
alembic revision --autogenerate -m "<message>"
alembic upgrade head
alembic downgrade -1
alembic upgrade head
```

1. Alterar o modelo em `app/model/`.
2. Gerar a revisão.
3. **Ler o ficheiro gerado antes de aplicar.** O autogenerate não deteta tudo (por exemplo, algumas mudanças em CHECK constraints) e um rename pode sair como apagar e criar, o que perde dados.
4. Aplicar, testar o `downgrade` e voltar a aplicar.
5. Atualizar o `DB.md`.

## Regras

- Nunca editar uma migration já aplicada a qualquer base. Escrever uma nova.
- Toda a migration tem `downgrade`, salvo exceção registada no `DB.md`.
- Nomes de constraints e índices iguais aos do `DB.md`.
- Regras de negócio na base: `NOT NULL`, `UNIQUE`, `CHECK`, índice único parcial, foreign keys.
- Foreign keys em `NO ACTION`. Nada em cascata.
- Datas em `timestamptz`.
- `alembic current` e `alembic history` para confirmar o estado.
