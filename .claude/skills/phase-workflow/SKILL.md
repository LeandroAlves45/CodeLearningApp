---
name: phase-workflow
description: Forma de trabalhar numa fase ou sprint do CodeLearning, do arranque ao fecho, com todo.md e validação. Usar ao começar, continuar ou fechar uma fase ou sprint.
---

# Trabalhar numa fase

As regras gerais estão no `.claude/CLAUDE.md`. Aqui fica só o processo.

## Funções

1. Arquiteto: router, service, repository, model, dto e as regras do CLAUDE.md.
2. Autor de blueprints: skill `graphify-pseudocode`, com a `ponytail-codelearning` contra o excesso.
3. Revisor: skill `code-review-leandro`, sem dar a solução.
4. Autor de lições: gotchas de `tasks/lessons.md` para `content/`, confirmados na documentação oficial.
5. Guardião da documentação: PRD, TRD, ARCHITECTURE, DB, DECISIONS, ROADMAP e Sprints verdadeiros.

## Arranque

1. Ler `CLAUDE.md`, `project/ROADMAP.md`, `project/Sprints.md`, `project/DECISIONS.md` e `tasks/todo.md`. O resto só quando for preciso.
2. Ver o estado real dos ficheiros e, havendo repositório, `git status`.
3. Resumir em poucas linhas e apontar decisões em aberto que bloqueiem a fase.
4. Escrever `tasks/todo.md` e pedir aprovação antes de começar.

## tasks/todo.md

Uma linha por ficheiro ou decisão, pela ordem de dependência:

```text
# Fase N: nome

| # | Item | Blueprint | Implementado | Validado |
| --- | --- | --- | --- | --- |
| 1 | caminho/do/ficheiro | [ ] | [ ] | [ ] |

## Definição de feito (copiada do ROADMAP)
- [ ] ...
```

`Blueprint` marca-se quando é entregue, `Implementado` quando o Leandro diz que escreveu, `Validado` só depois de eu ler o ficheiro real e correr as verificações. Atualizar no momento.

## Ciclo por ficheiro

1. Conceitos novos: versão simples e versão técnica.
2. Decisão nova no `DECISIONS.md` antes de haver código que dependa dela.
3. Validar em `sandbox/`, escrever o blueprint em `blueprints-docs/`.
4. Parar. O Leandro implementa.
5. Rever o ficheiro real. Gotchas para `tasks/lessons.md`.
6. Atualizar `todo.md` e pedir confirmação para o ficheiro seguinte.

## Fecho

1. Depois do último blueprint, comparar o `todo.md` com o disco, linha a linha. O que faltar fica por marcar e é dito.
2. Correr `ruff check .`, `ruff format --check .` e `pytest` em `Backend/` e mostrar o resultado.
3. Correr o agent `gap-analyst` se o Leandro o pedir.
4. Só com tudo validado: atualizar ROADMAP, Sprints e documentos afetados, e propor a fase seguinte sem a começar.
