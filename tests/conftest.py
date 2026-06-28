#Fixtures e dublês compartilhados pelos testes.
from __future__ import annotations
from typing import Iterable
import pytest
from app.domain.models import Player, Property
from app.domain.policies import Aleatorio, Cauteloso, Exigente, Impulsivo

# Dado falso que devolve uma sequência pré-definida de rolagens.
# Tem a mesma interface de `Dice` (`.rolar()`), permitindo montar cenários
# exatos sem depender do acaso. Cicla a lista se ela acabar.
class DadoRoteirizado:
    def __init__(self, rolagens: Iterable[int]) -> None:
        self._rolagens = list(rolagens)
        self._i = 0

    def rolar(self) -> int:
        valor = self._rolagens[self._i % len(self._rolagens)]
        self._i += 1
        return valor


@pytest.fixture
def jogador_impulsivo() -> Player:
    return Player(nome="impulsivo", policy=Impulsivo())


@pytest.fixture
def quatro_jogadores() -> list[Player]:
    return [
        Player(nome="impulsivo", policy=Impulsivo()),
        Player(nome="exigente", policy=Exigente()),
        Player(nome="cauteloso", policy=Cauteloso()),
        Player(nome="aleatorio", policy=Aleatorio()),
    ]

#Cria um tabuleiro pequeno a partir de pares (custo, aluguel).
def tabuleiro_simples(pares: list[tuple[int, int]]) -> list[Property]:
    return [Property(posicao=i, custo=c, aluguel=a) for i, (c, a) in enumerate(pares)]
