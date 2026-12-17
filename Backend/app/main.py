"""Ponto de entrada da API: cria a aplicação FastAPI e regista os routers."""

from fastapi import FastAPI

from app.router import health

app = FastAPI(title="CodeLearning API")
app.include_router(health.router)
