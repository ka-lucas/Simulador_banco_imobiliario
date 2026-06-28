#Entidades de domínio 
from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Optional

from app.config import SALDO_INICIAL

if TYPE_CHECKING:  # evita import circular em tempo de execução
    from app.domain.policies import BuyPolicy

#Uma casa do tabuleiro.
@dataclass
class Property:
    posicao: int
    custo: int
    aluguel: int
    dono: Optional["Player"] = None

    @property
    def tem_dono(self) -> bool:
        return self.dono is not None

#Um bot na partida. `policy` define se ele compra ou não uma propriedade.
@dataclass
class Player:

    nome: str
    policy: "BuyPolicy"
    ordem_turno: int = 0
    saldo: int = SALDO_INICIAL
    posicao: int = 0
    ativo: bool = True

#Resultado puro de uma partida
@dataclass
class MatchResult:
    vencedor: Player
    ranking: list[Player] = field(default_factory=list)
