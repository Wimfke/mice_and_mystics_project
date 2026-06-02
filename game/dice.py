from dataclasses import dataclass

import random

@dataclass(frozen=True)
class DieFace:
    count: int
    symbol: str
    star: bool

DIE = [
    DieFace(1, "cheese", False),
    DieFace(2, "sword", True),
    DieFace(3, "sword_shield", False),
    DieFace(3, "sword_shield", True),
    DieFace(1, "bow", True),
    DieFace(2, "bow", False)
]

def roll(die, count):
    return [random.choice(die) for _ in range(count)]

result = roll(DIE, 3)

total_count = sum(face.count for face in result)
symbols = [face.symbol for face in result]
stars = sum(face.star for face in result)

print(f"Count: {total_count}, Symbols: {symbols}, stars: {stars}")
