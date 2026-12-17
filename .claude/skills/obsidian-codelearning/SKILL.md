---
name: obsidian-codelearning
description: Gere a memória em ficheiros do CodeLearning (`.claude/memory/` e `.claude/tasks/lessons.md`). Usar quando o pedido depende de história do projeto, quando o Leandro pede para carregar ou guardar memória, ou no fecho de uma fase.
---

# Memória do CodeLearning

A memória é contexto auxiliar, nunca uma segunda especificação.

## Precedência

1. Pedido explícito do Leandro.
2. `.claude/CLAUDE.md`.
3. `.claude/project/` e `.claude/docs_about_app/PRD.md`.
4. Código atual.
5. `.claude/memory/`.

Uma contradição corrige-se na memória, não no código.

## Onde escrever

| O quê | Onde |
| --- | --- |
| Decisão | `.claude/project/DECISIONS.md` |
| Estado de fase ou sprint | `.claude/project/ROADMAP.md` e `Sprints.md` |
| Gotcha (futura lição) | `.claude/tasks/lessons.md`, no formato do ficheiro |
| Padrão reutilizável | `.claude/memory/Patterns/` |
| Checklist da fase atual | `.claude/tasks/todo.md` (skill `phase-workflow`) |

Não criar pastas novas antes de haver conteúdo. Ligar em vez de copiar.

## Quando escrever

Só se houver: decisão aprovada, fase ou sprint que mudou de estado, gotcha real, padrão que se repete, ou pedido do Leandro.

## Antes de escrever

Confirmar o facto no código, num teste ou na documentação. Nunca declarar um teste verde sem o ter corrido. Nunca guardar credenciais, tokens, connection strings nem conteúdo de ficheiros protegidos.

## Ao carregar

Ler só o que o pedido precisa. Correr `git status --short` antes de planear, quando houver repositório.
