#Cada estratégia de compra é testada isoladamente
from __future__ import annotations
import random
from app.domain.models import Player, Property
from app.domain.policies import Aleatorio, Cauteloso, Exigente, Impulsivo

def _player(policy, saldo=300):
    return Player(nome=policy.nome, policy=policy, saldo=saldo)


def _prop(custo=100, aluguel=40):
    return Property(posicao=0, custo=custo, aluguel=aluguel)


def test_impulsivo_compra_sempre():
    policy = Impulsivo()
    assert policy.deve_comprar(_player(policy), _prop(), random.Random(0)) is True


def test_exigente_compra_quando_aluguel_maior_que_50():
    policy = Exigente()
    assert policy.deve_comprar(_player(policy), _prop(aluguel=51), random.Random(0)) is True


def test_exigente_nao_compra_no_limite_50():
    policy = Exigente()
    assert policy.deve_comprar(_player(policy), _prop(aluguel=50), random.Random(0)) is False


def test_cauteloso_compra_se_sobra_reserva_de_80():
    policy = Cauteloso()
    # saldo 200 - custo 120 = 80 (exatamente a reserva) -> compra
    assert policy.deve_comprar(_player(policy, saldo=200), _prop(custo=120), random.Random(0)) is True


def test_cauteloso_nao_compra_se_reserva_ficaria_abaixo_de_80():
    policy = Cauteloso()
    # saldo 200 - custo 121 = 79 -> não compra
    assert policy.deve_comprar(_player(policy, saldo=200), _prop(custo=121), random.Random(0)) is False


def test_aleatorio_segue_a_probabilidade_do_rng():
    policy = Aleatorio()
    # random() < 0.5 -> compra; com seed fixa o resultado é determinístico.
    seed_que_compra = random.Random(1)  # primeiro random() ~0.134
    assert policy.deve_comprar(_player(policy), _prop(), seed_que_compra) is True
