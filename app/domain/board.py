#Construção do tabuleiro a partir da configuração.
from __future__ import annotations

from app.config import TABULEIRO
from app.domain.models import Property


def criar_tabuleiro_padrao() -> list[Property]:
    """Cria as 20 propriedades, sem dono, na ordem definida em `config.TABULEIRO`."""
    return [
        Property(posicao=i, custo=custo, aluguel=aluguel)
        for i, (custo, aluguel) in enumerate(TABULEIRO)
    ]
