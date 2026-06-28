#Parâmetros centrais da simulação.
from __future__ import annotations

# --- Regras gerais (vindas do enunciado) ---
SALDO_INICIAL: int = 300
BONUS_VOLTA: int = 100
MAX_RODADAS: int = 1000
FACES_DADO: int = 6

# --- Limiares de comportamento dos bots ---
LIMIAR_EXIGENTE: int = 50   # exigente compra se aluguel > 50
RESERVA_CAUTELOSO: int = 80  # cauteloso compra se sobrar >= 80 após a compra

# --- Tabuleiro padrão: 20 propriedades (custo, aluguel) ---
# O enunciado NÃO define valores. Escolhemos um tabuleiro fixo com aluguéis
# tanto acima quanto abaixo de 50, para que o comportamento "exigente" de fato
# discrimine algumas casas. Os custos crescem ao longo do tabuleiro.
TABULEIRO: list[tuple[int, int]] = [
    # (custo, aluguel)
    (60, 12),
    (80, 18),
    (100, 25),
    (120, 30),
    (140, 35),
    (160, 45),
    (180, 55),
    (200, 60),
    (220, 70),
    (240, 80),
    (90, 22),
    (110, 28),
    (130, 40),
    (150, 48),
    (170, 52),
    (190, 58),
    (210, 65),
    (230, 75),
    (250, 90),
    (150, 50),
]
