---
name: webapp-testing
description: Verificar o frontend Angular do CodeLearning num browser com Playwright para Python (fase 7). Usar para testar o ciclo de aprendizagem, depurar a UI, tirar capturas ou ler logs do browser.
license: Complete terms in LICENSE.txt
---

# Testes no browser

Só na fase 7. O Playwright ainda não é dependência do projeto: propõe-no e regista a decisão antes de instalar.

## Servidores

`scripts/with_server.py` arranca e para servidores. Correr primeiro com `--help` e usar como caixa preta.

```bash
python scripts/with_server.py \
  --server "cd Backend && python -m uvicorn app.main:app" --port 8000 \
  --server "cd Frontend && npm start" --port 4200 \
  -- python your_automation.py
```

O comando e a porta do Angular confirmam-se no `Frontend/package.json`.

## Padrão: observar e depois agir

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("http://localhost:4200")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="inspect.png", full_page=True)
    browser.close()
```

1. Esperar a página renderizar antes de ler o DOM.
2. Descobrir seletores pela captura ou pelo DOM, preferindo `role=` e `text=`.
3. Agir e confirmar o resultado visível.

Exemplos em `examples/`.
