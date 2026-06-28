#Dado equiprovável, com a aleatoriedade isolada 

from __future__ import annotations

import random

from app.config import FACES_DADO


class Dice:
    def __init__(self, rng: random.Random, faces: int = FACES_DADO) -> None:
        self._rng = rng
        self._faces = faces

    def rolar(self) -> int:
        return self._rng.randint(1, self._faces)
