"""Projétil disparado pela esfera."""
import math
from src import config

class Projectile:
    def __init__(
        self, x, y, vx, vy,
        color=(1.0, 1.0, 1.0, 0.96),
        radius=8.0,
        angular_velocity=0.0
    ):
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.color, self.radius = color, radius
        self.angular_velocity = angular_velocity
        self.angular_time = 0.0
        self.max_angular_time = 0.8
        self.alive = True

    def update(self, dt):
        # Aplica rotação somente durante um período limitado.
        if self.angular_velocity != 0:
            remaining_time = self.max_angular_time - self.angular_time
            rotation_time = min(dt, max(0.0, remaining_time))

            angle = self.angular_velocity * rotation_time

            cos_a = math.cos(angle)
            sin_a = math.sin(angle)

            vx = self.vx * cos_a - self.vy * sin_a
            vy = self.vx * sin_a + self.vy * cos_a

            self.vx = vx
            self.vy = vy

            self.angular_time += rotation_time

            if self.angular_time >= self.max_angular_time:
                self.angular_velocity = 0.0

        self.x += self.vx * dt
        self.y += self.vy * dt

        # Remove quando ultrapassa o contorno elíptico da ilha.
        rx = config.ARENA_RADIUS_X + 20
        ry = config.ARENA_RADIUS_Y + 20
        nx = (self.x - config.ARENA_CENTER_X) / rx
        ny = (self.y - config.ARENA_CENTER_Y) / ry
        if nx * nx + ny * ny > 1.0:
            self.alive = False

    def draw(self, renderer, texture):
        s = self.radius * 3
        renderer.draw_quad(self.x, self.y, s, s, color=self.color, texture=texture)
