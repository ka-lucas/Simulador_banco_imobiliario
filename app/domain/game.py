# loop de rodadas e todas as regras do jogo.
from __future__ import annotations

import random

from app.config import BONUS_VOLTA, MAX_RODADAS
from app.domain.dice import Dice
from app.domain.models import MatchResult, Player, Property


class Game:
    def __init__(
        self,
        jogadores: list[Player],
        tabuleiro: list[Property],
        dado: Dice,
        rng: random.Random,
        max_rodadas: int = MAX_RODADAS,
    ) -> None:
        self.jogadores = jogadores
        self.tabuleiro = tabuleiro
        self.dado = dado
        self.rng = rng
        self.max_rodadas = max_rodadas

    # --- ciclo principal ---------------------------------------------------

    def play(self) -> MatchResult:
        self._sortear_ordem_de_turno()

        for _ in range(self.max_rodadas):
            for jogador in self.jogadores:
                if not jogador.ativo:
                    continue
                self._jogar_turno(jogador)

                ativos = [j for j in self.jogadores if j.ativo]
                if len(ativos) == 1:
                    return self._resultado(vencedor=ativos[0])

        # Esgotou as rodadas: vence quem tiver mais saldo (desempate por ordem).
        return self._resultado_por_timeout()

    # --- passos de um turno ------------------------------------------------

    def _jogar_turno(self, jogador: Player) -> None:
        passos = self.dado.rolar()
        self._mover(jogador, passos)

        casa = self.tabuleiro[jogador.posicao]
        if not casa.tem_dono:
            self._tentar_comprar(jogador, casa)
        elif casa.dono is not jogador:
            self._pagar_aluguel(jogador, casa)

        if jogador.saldo < 0:
            self._eliminar(jogador)

    def _mover(self, jogador: Player, passos: int) -> None:
        nova_posicao = jogador.posicao + passos
        if nova_posicao >= len(self.tabuleiro):  # completou uma volta
            jogador.saldo += BONUS_VOLTA
        jogador.posicao = nova_posicao % len(self.tabuleiro)

    def _tentar_comprar(self, jogador: Player, casa: Property) -> None:
        # Regra universal: só compra se tiver o dinheiro da venda...
        if jogador.saldo < casa.custo:
            return
        # ...e se a estratégia do bot quiser comprar.
        if jogador.policy.deve_comprar(jogador, casa, self.rng):
            jogador.saldo -= casa.custo
            casa.dono = jogador

    def _pagar_aluguel(self, jogador: Player, casa: Property) -> None:
        assert casa.dono is not None
        jogador.saldo -= casa.aluguel
        casa.dono.saldo += casa.aluguel

    def _eliminar(self, jogador: Player) -> None:
        jogador.ativo = False
        for casa in self.tabuleiro:  # propriedades voltam a ser compráveis
            if casa.dono is jogador:
                casa.dono = None

    # --- resultados --------------------------------------------------------

    def _sortear_ordem_de_turno(self) -> None:
        self.rng.shuffle(self.jogadores)
        for indice, jogador in enumerate(self.jogadores):
            jogador.ordem_turno = indice

    def _ranking(self) -> list[Player]:
        # Ordena por saldo desc; empate resolvido pela ordem de turno (quem
        # jogou antes vem primeiro).
        return sorted(self.jogadores, key=lambda j: (-j.saldo, j.ordem_turno))

    def _resultado(self, vencedor: Player) -> MatchResult:
        return MatchResult(vencedor=vencedor, ranking=self._ranking())

    def _resultado_por_timeout(self) -> MatchResult:
        ranking = self._ranking()
        return MatchResult(vencedor=ranking[0], ranking=ranking)
