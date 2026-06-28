#Regras de uma jogada: compra, aluguel, bônus de volta e eliminação
from __future__ import annotations
import random
from app.domain.game import Game
from app.domain.models import Player
from app.domain.policies import Cauteloso, Exigente, Impulsivo
from .conftest import DadoRoteirizado, tabuleiro_simples

def _game(jogadores, pares, rolagens):
    return Game(
        jogadores=jogadores,
        tabuleiro=tabuleiro_simples(pares),
        dado=DadoRoteirizado(rolagens),
        rng=random.Random(0),
        max_rodadas=10,
    )


def test_comprar_reduz_saldo_e_atribui_dono():
    jogador = Player(nome="impulsivo", policy=Impulsivo(), saldo=300)
    game = _game([jogador], pares=[(0, 0), (100, 40)], rolagens=[1])
    game._sortear_ordem_de_turno()

    game._jogar_turno(jogador)

    assert jogador.posicao == 1
    assert jogador.saldo == 200
    assert game.tabuleiro[1].dono is jogador


def test_nao_compra_propriedade_com_dono_e_paga_aluguel():
    dono = Player(nome="impulsivo", policy=Impulsivo(), saldo=300)
    visitante = Player(nome="exigente", policy=Exigente(), saldo=300)
    game = _game([dono, visitante], pares=[(0, 0), (100, 40)], rolagens=[1])
    game.tabuleiro[1].dono = dono

    game._jogar_turno(visitante)

    assert game.tabuleiro[1].dono is dono       # dono não muda
    assert visitante.saldo == 260               # pagou 40 de aluguel
    assert dono.saldo == 340                     # recebeu o aluguel


def test_nao_compra_sem_saldo_suficiente():
    jogador = Player(nome="impulsivo", policy=Impulsivo(), saldo=50)
    game = _game([jogador], pares=[(0, 0), (100, 40)], rolagens=[1])

    game._jogar_turno(jogador)

    assert game.tabuleiro[1].dono is None       # não conseguiu comprar
    assert jogador.saldo == 50


def test_bonus_de_100_ao_completar_a_volta():
    jogador = Player(nome="cauteloso", policy=Cauteloso(), saldo=300, posicao=3)
    # tabuleiro de 4 casas; andar 2 a partir da casa 3 -> dá a volta para a casa 1
    game = _game([jogador], pares=[(0, 0), (0, 0), (0, 0), (0, 0)], rolagens=[2])

    game._jogar_turno(jogador)

    assert jogador.posicao == 1
    assert jogador.saldo == 400                  # ganhou 100 pela volta


def test_eliminacao_libera_propriedades():
    devedor = Player(nome="impulsivo", policy=Impulsivo(), saldo=30)
    dono = Player(nome="exigente", policy=Exigente(), saldo=300)
    game = _game([devedor, dono], pares=[(0, 0), (100, 100)], rolagens=[1])
    # dono possui as casas 0 e 1; devedor cai na 1 e não consegue pagar 100
    game.tabuleiro[0].dono = devedor   # também: devedor possuía algo
    game.tabuleiro[1].dono = dono

    game._jogar_turno(devedor)

    assert devedor.saldo < 0
    assert devedor.ativo is False
    assert game.tabuleiro[0].dono is None        # propriedade do eliminado liberada
