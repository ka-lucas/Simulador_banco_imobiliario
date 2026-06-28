from __future__ import annotations
import random
from typing import Optional
from app.domain.board import criar_tabuleiro_padrao
from app.domain.dice import Dice
from app.domain.game import Game
from app.domain.models import Player
from app.domain.policies import Aleatorio, Cauteloso, Exigente, Impulsivo

#quatro comportamentos definidos no enunciado.
def _criar_jogadores() -> list[Player]:
    return [
        Player(nome="impulsivo", policy=Impulsivo()),
        Player(nome="exigente", policy=Exigente()),
        Player(nome="cauteloso", policy=Cauteloso()),
        Player(nome="aleatorio", policy=Aleatorio()),
    ]

#Roda uma partida e devolve `{"vencedor": str, "jogadores": [str, ...]}`
def simular_partida(seed: Optional[int] = None) -> dict:
    rng = random.Random(seed)
    jogadores = _criar_jogadores()
    tabuleiro = criar_tabuleiro_padrao()
    dado = Dice(rng)

    resultado = Game(jogadores, tabuleiro, dado, rng).play()

    return {
        "vencedor": resultado.vencedor.nome,
        "jogadores": [jogador.nome for jogador in resultado.ranking],
    }
