"""Desafio gráfico adicional: sistema de partículas (Etapa 7)."""
import random
from dataclasses import dataclass


@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    life: float
    max_life: float
    size: float
    color: tuple


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, color=(1, 0.8, 0.3, 1), count=1, speed=40.0, life=0.6, size=14.0):
        for _ in range(count):
            self.particles.append(Particle(
                x, y, random.uniform(-speed, speed), random.uniform(-speed, speed),
                life, life, size, color))

    def update(self, dt):
        for p in self.particles:
            p.x += p.vx * dt
            p.y += p.vy * dt
            p.life -= dt
        self.particles = [p for p in self.particles if p.life > 0]

    def draw(self, renderer, texture):
        renderer.set_additive(True)
        for p in self.particles:
            t = p.life / p.max_life                 # desvanece e encolhe com o tempo
            c = (p.color[0], p.color[1], p.color[2], t)
            renderer.draw_quad(p.x, p.y, p.size * t, p.size * t, color=c, texture=texture)
        renderer.set_additive(False)
        # TODO (otimização): instanced rendering / VBO dinâmico se houver muitas partículas.
