---
name: security
description: Segurança da API FastAPI do CodeLearning. Usar ao desenhar ou rever endpoints, configuração, o importer e, na fase 6, a autenticação.
---

# Segurança

App local com um único utilizador e sem deploy. Aplica o que a fase atual precisa.

## Agora

- Segredos só em `.env`, nunca no Git, em logs ou em mensagens. `.env.example` sem valores reais.
- Input validado por DTOs Pydantic: tipos, limites e exatamente um de `answer` ou `choice_id`.
- Queries com SQLAlchemy `select()`. Nunca SQL montado com texto do utilizador.
- Respostas por DTO. Nunca devolver respostas aceites nem `is_correct` antes do attempt.
- Erros sem stack traces nem detalhes da base de dados.
- Importer: ler apenas dentro de `CONTENT_DIR`.
- Dependências novas só com necessidade e versão fixada.

## Depois

- Fase 6: passwords só como hash. Bibliotecas e tokens decididos nessa fase, após pesquisa (D-011). Não antecipar.
- Fase 7: CORS só com as origens de `CORS_ORIGINS`, nunca `*`.
- Rate limiting só se a app for publicada.

Confirma qualquer API na documentação oficial antes de a recomendar.
