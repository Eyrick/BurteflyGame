"""Projétil disparado pela esfera."""
import math
from src import config


class Projectile:
    def __init__(self, x, y, vx, vy, color=(1.0, 0.4, 0.6, 1.0), radius=8.0):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.color, self.radius = color, radius
        self.alive = True

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        if math.hypot(self.x, self.y) > config.ARENA_RADIUS + 20:   # fora da arena
            self.alive = False

    def draw(self, renderer, texture):
        s = self.radius * 3
        renderer.draw_quad(self.x, self.y, s, s, color=self.color, texture=texture)
