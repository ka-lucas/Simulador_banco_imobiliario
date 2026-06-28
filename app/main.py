# cria a aplicação FastAPI e registra as rotas.
from __future__ import annotations
from fastapi import FastAPI
from app.api.routes import router

def create_app() -> FastAPI:
    app = FastAPI(
        title="Desafio BP — Simulador de Banco Imobiliário",
        version="1.0.0",
        description=(
            "Simula uma partida entre quatro bots (impulsivo, exigente, "
            "cauteloso, aleatorio) e retorna o vencedor e o ranking por saldo."
        ),
    )
    app.include_router(router)
    return app


app = create_app()
