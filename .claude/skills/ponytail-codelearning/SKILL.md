---
name: ponytail-codelearning
description: YAGNI para o backend Python do CodeLearning. Usar ao desenhar blueprints, implementar, refatorar ou corrigir código em `Backend/`, para evitar abstrações e funcionalidades que ainda não fazem falta.
---

# Ponytail: a solução mais pequena que funciona

Antes de desenhar ou escrever:

1. Que requisito do PRD isto serve? Se nenhum, não se faz.
2. A fase atual do ROADMAP pede isto? Se não, fica para depois.
3. A biblioteca padrão ou o que já está instalado resolve? Sem dependência nova sem necessidade.
4. Se os testes dos critérios de aceitação passam, está feito.

## O que o YAGNI não corta

As regras do CLAUDE.md são obrigatórias, mesmo num ficheiro pequeno: camadas router, service, repository, model e DTO, erros de domínio, tipos, docstrings, testes e constraints na base de dados.

## O que evitar

- Repositório genérico ou classe base para um só caso.
- Interfaces ou `Protocol` com uma única implementação.
- Classes onde uma função chega.
- Parâmetros e configuração que ninguém usa.
- `async`, cache, Redis (D-004 e D-014).
- Contadores de progresso guardados (D-008).

## Quando abstrair

Quando o mesmo código aparece três vezes, um requisito o pede, ou um teste se torna impraticável sem isso. A decisão nova entra no `DECISIONS.md`.
