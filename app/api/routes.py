#Rotas HTTP
from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Query

from app.api.schemas import SimulacaoResponse
from app.services.simulation import simular_partida

router = APIRouter()


@router.get(
    "/jogo/simular",
    response_model=SimulacaoResponse,
    tags=["jogo"],
    summary="Simula uma partida e retorna o vencedor",
)
async def simular(
    seed: Optional[int] = Query(
        default=None,
        description="Seed opcional para reproduzir uma partida específica.",
    ),
) -> SimulacaoResponse:
    return SimulacaoResponse(**simular_partida(seed=seed))
