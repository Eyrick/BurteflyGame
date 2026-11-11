"""Jogador: borboleta controlada por WASD/setas."""
import math
from src import config


class Butterfly:
    FRAME_SEQUENCE = (0, 1, 2, 3, 2, 1)   # ping-pong das asas (spritesheet de 4 quadros)

    def __init__(self):
        self.x, self.y = 0.0, -config.ARENA_RADIUS * 0.5
        self.speed = config.BUTTERFLY_SPEED
        self.speed_multiplier = 1.0          # Speed Boost (Etapa 7) -> 1.5
        self.radius = config.BUTTERFLY_HITBOX_RADIUS
        self.tilt = 0.0
        self._anim_time = 0.0
        # TODO (Etapa 5): estado (NORMAL / CASULO / ECLOSAO), invulnerabilidade, vidas.

    def update(self, dt, axis):
        ax, ay = axis                                           # já normalizado pelo Input
        self.x += ax * self.speed * self.speed_multiplier * dt  # [R04] translação dinâmica
        self.y += ay * self.speed * self.speed_multiplier * dt
        self._clamp_to_arena()
        target_tilt = -ax * 0.35
        self.tilt += (target_tilt - self.tilt) * min(1.0, 10 * dt)   # [R04] rotação suavizada
        self._anim_time += dt                                   # [R07] animação das asas

    def _clamp_to_arena(self):
        limit = config.ARENA_RADIUS - self.radius
        dist = math.hypot(self.x, self.y)
        if dist > limit:
            self.x, self.y = self.x * limit / dist, self.y * limit / dist

    @property
    def frame(self):
        i = int(self._anim_time * config.WING_FPS) % len(self.FRAME_SEQUENCE)
        return self.FRAME_SEQUENCE[i]

    def draw(self, renderer, texture, frames=4):
        uv = (self.frame / frames, 0.0, 1.0 / frames, 1.0)     # [R06] recorte do spritesheet
        s = config.BUTTERFLY_DRAW_SIZE
        renderer.draw_quad(self.x, self.y, s, s, angle=self.tilt, texture=texture, uv_rect=uv)
