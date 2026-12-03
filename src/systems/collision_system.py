
"""Detecção e resolução de colisões."""
import math

def check_butterfly_collision(butterfly, projectiles):
    dx = butterfly.x - projectiles.x
    dy = butterfly.y - projectiles.y
    distance = math.hypot(dx, dy)
    return distance < butterfly.radius + projectiles.radius

def circles_overlap(ax, ay, ar, bx, by, br):
    return math.hypot(ax - bx, ay - by) <= ar + br


def resolve_projectile_collisions(projectiles):
    """Resolve colisões elásticas entre projéteis."""

    for i, first in enumerate(projectiles):

        if not first.alive:
            continue

        for second in projectiles[i + 1:]:

            if not second.alive:
                continue

            dx = second.x - first.x
            dy = second.y - first.y

            distance = math.hypot(dx, dy)
            minimum_distance = first.radius + second.radius

            # Não existe colisão.
            if distance >= minimum_distance:
                continue

            # Evita divisão por zero.
            if distance < 0.000001:
                continue

            # Direção normal da colisão.
            nx = dx / distance
            ny = dy / distance

            # Velocidade relativa.
            relative_vx = second.vx - first.vx
            relative_vy = second.vy - first.vy

            # Verifica se estão se aproximando.
            velocity_normal = (
                relative_vx * nx +
                relative_vy * ny
            )

            if velocity_normal >= 0:
                continue

            # Colisão elástica entre massas iguais.
            first.vx += velocity_normal * nx
            first.vy += velocity_normal * ny

            second.vx -= velocity_normal * nx
            second.vy -= velocity_normal * ny

            # Corrige a sobreposição entre os projéteis.
            overlap = minimum_distance - distance

            first.x -= nx * overlap / 2
            first.y -= ny * overlap / 2

            second.x += nx * overlap / 2
            second.y += ny * overlap / 2
