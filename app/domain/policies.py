#Estratégias de compra dos bots (padrão Strategy).
# Cada comportamento descrito no enunciado vira uma classe com a mesma interface.
# Isso mantém o código aberto à extensão (basta criar uma nova policy) e permite
# testar cada bot isoladamente.
# Importante: a policy expressa apenas a *preferência* do bot. As regras universais
# — "a propriedade não tem dono" e "o jogador tem o dinheiro da venda" — são
# responsabilidade da engine (`game.py`), não da policy.

from __future__ import annotations
import random
from typing import Protocol, runtime_checkable
from app.config import LIMIAR_EXIGENTE, RESERVA_CAUTELOSO
from app.domain.models import Player, Property

#Contrato de uma estratégia de compra.
@runtime_checkable
class BuyPolicy(Protocol):
    nome: str

    def deve_comprar(
        self, jogador: Player, propriedade: Property, rng: random.Random
    ) -> bool:
        ...

#Compra qualquer propriedade sobre a qual parar.
class Impulsivo:
    nome = "impulsivo"

    def deve_comprar(self, jogador, propriedade, rng) -> bool:
        return True

#Compra apenas se o aluguel for maior que 50.
class Exigente:
    nome = "exigente"

    def deve_comprar(self, jogador, propriedade, rng) -> bool:
        return propriedade.aluguel > LIMIAR_EXIGENTE

#Compra apenas se sobrar uma reserva de pelo menos 80 após a compra.
class Cauteloso:
    nome = "cauteloso"

    def deve_comprar(self, jogador, propriedade, rng) -> bool:
        return jogador.saldo - propriedade.custo >= RESERVA_CAUTELOSO

#compra com probabilidade de 50% (aleatório)
class Aleatorio:
    nome = "aleatorio"

    def deve_comprar(self, jogador, propriedade, rng) -> bool:
        return rng.random() < 0.5
