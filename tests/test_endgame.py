#Condições de fim de jogo: último de pé, timeout e desempate.
from __future__ import annotations
import random
from app.domain.game import Game
from app.domain.models import Player
from app.domain.policies import Impulsivo
from .conftest import DadoRoteirizado, tabuleiro_simples

def test_ultimo_de_pe_vence_antes_do_timeout():
    vencedor = Player(nome="impulsivo", policy=Impulsivo(), saldo=300)
    perdedor = Player(nome="exigente", policy=Impulsivo(), saldo=10)
    # perdedor cai na casa 1 (aluguel 100) do vencedor e fica negativo.
    game = Game(
        jogadores=[vencedor, perdedor],
        tabuleiro=tabuleiro_simples([(0, 0), (100, 100)]),
        dado=DadoRoteirizado([1]),
        rng=random.Random(0),
        max_rodadas=1000,
    )
    game.tabuleiro[1].dono = vencedor

    resultado = game.play()

    assert resultado.vencedor is vencedor
    assert perdedor.ativo is False


def test_timeout_vence_quem_tem_mais_saldo():
    # Ninguém é eliminado; tabuleiro sem custo/aluguel -> chega ao limite de rodadas.
    a = Player(nome="impulsivo", policy=Impulsivo(), saldo=300)
    b = Player(nome="exigente", policy=Impulsivo(), saldo=300)
    game = Game(
        jogadores=[a, b],
        tabuleiro=tabuleiro_simples([(0, 0), (0, 0)]),
        dado=DadoRoteirizado([1]),
        rng=random.Random(0),
        max_rodadas=2,
    )
    a.saldo = 500  # forçamos um vencedor claro por saldo

    resultado = game.play()

    assert resultado.vencedor is a
    assert resultado.ranking[0] is a


def test_desempate_por_ordem_de_turno():
    # Dois jogadores com o MESMO saldo -> vence quem tem menor ordem de turno.
    a = Player(nome="impulsivo", policy=Impulsivo(), saldo=300)
    b = Player(nome="exigente", policy=Impulsivo(), saldo=300)
    game = Game(
        jogadores=[a, b],
        tabuleiro=tabuleiro_simples([(0, 0), (0, 0)]),
        dado=DadoRoteirizado([1]),
        rng=random.Random(0),
        max_rodadas=1,
    )
    # Fixa a ordem de turno manualmente (a antes de b) e checa o ranking.
    a.ordem_turno, b.ordem_turno = 0, 1
    ranking = game._ranking()

    assert ranking[0] is a
    assert ranking[1] is b
