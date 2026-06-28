from __future__ import annotations
from pydantic import BaseModel, Field
class SimulacaoResponse(BaseModel):
    vencedor: str = Field(
        ...,
        description="Nome do comportamento do jogador vencedor.",
        examples=["cauteloso"],
    )
    jogadores: list[str] = Field(
        ...,
        description="Nomes dos jogadores ordenados por saldo (do maior para o menor).",
        examples=[["cauteloso", "aleatorio", "exigente", "impulsivo"]],
    )
