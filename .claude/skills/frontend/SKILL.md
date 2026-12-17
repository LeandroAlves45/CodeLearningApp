---
name: frontend
description: Convenções de design, acessibilidade e performance para o frontend Angular do CodeLearning (fase 7). Usar ao escrever ou rever ficheiros em `Frontend/`.
---

# Frontend

Angular, só na fase 7. A versão e a biblioteca de estilos decidem-se no início da fase e ficam no `DECISIONS.md`. Confirma as APIs na documentação oficial dessa versão.

## Código

- Componentes standalone, sem `NgModule` em código novo.
- HTTP só em services. Modelos espelham os DTOs do `ARCHITECTURE.md`.
- Sem `any` nem `!` para calar o compilador.
- A API decide o que está certo. A UI nunca avalia respostas.
- Texto visível em PT-PT.

## Ecrãs

Ciclo do PRD 6.1: tópico, lição, exercício, progresso. Cada ecrã tem loading, erro e vazio.

## Design

- Cores, espaços e tipografia em tokens, sem valores soltos nos componentes.
- Grid para 2D, Flexbox para 1D. HTML semântico.

## Acessibilidade

- Tudo utilizável por teclado, com foco visível.
- Inputs com `label`. Contraste 4.5:1 em texto normal.
- A cor nunca é o único sinal de certo ou errado.
- `aria-live` no resultado da resposta. Respeitar `prefers-reduced-motion`.

## Performance

- Carregamento por rota. Não importar uma biblioteca inteira por uma função.
- Medir antes de otimizar.
