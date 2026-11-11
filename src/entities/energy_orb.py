"""Esfera de energia: dispara projéteis (Etapa 4)."""
import math
from src import config


class EnergyOrb:
    def __init__(self):
        self.x, self.y = 0.0, 0.0
        self.radius = config.ORB_RADIUS
        self._time = 0.0
        # TODO (Etapa 4): velocidade, ricochete, direção aleatória (ondas 4-10),
        # timer de disparo e geração de projéteis por padrão.

    def update(self, dt, wave_index=0):
        self._time += dt

    def draw(self, renderer, texture):
        pulse = 1.0 + 0.08 * math.sin(self._time * 4)           # [R07] animação por escala
        size = self.radius * 2.6 * pulse
        renderer.draw_quad(self.x, self.y, size, size, texture=texture)
