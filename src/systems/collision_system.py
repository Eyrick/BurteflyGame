"""[R11] Detecção de colisões (círculo x círculo)."""
import math


def circles_overlap(ax, ay, ar, bx, by, br):
    return math.hypot(ax - bx, ay - by) <= ar + br


class CollisionSystem:
    # TODO (Etapa 5): borboleta x projéteis -> dano; (Etapa 7) borboleta x Speed Boost.
    pass
