"""Borboleta controlável, com suporte a cores distintas no modo cooperativo."""
import math
from src import config
from src.systems.sprite_animation import SpriteAnimation


class Butterfly:
    FRAME_SEQUENCE = (0, 1, 2, 3, 2, 1)

    def __init__(self, x=None, y=None, tint=(1.0, 1.0, 1.0, 1.0)):
        self.x = 0.0 if x is None else float(x)
        self.y = (config.ARENA_CENTER_Y - config.BUTTERFLY_ARENA_RADIUS_Y * 0.5) if y is None else float(y)
        self.tint = tint
        self.speed = config.BUTTERFLY_SPEED
        self.speed_multiplier = 1.0
        self.radius = config.BUTTERFLY_HITBOX_RADIUS
        self.tilt = 0.0
        self._anim_time = 0.0
        self.state = "NORMAL"
        self.state_timer = 0.0
        self.cocoon_duration = 3.0
        self.hatching_duration = 1.0
        self.break_started = False

    def set_effect_textures(self, transformation, aura, cocoon_break, rebirth):
        self.transformation_animation = SpriteAnimation(transformation, 10, 0.83)
        self.aura_animation = SpriteAnimation(aura, 8, 1.0, loop=True)
        self.break_animation = SpriteAnimation(cocoon_break, 12, 1.0)
        self.rebirth_animation = SpriteAnimation(rebirth, 12, 1.0)

    def take_damage(self):
        if self.state != "NORMAL":
            return False
        self.state = "TRANSFORMACAO"
        self.state_timer = 0.83
        self.transformation_animation = SpriteAnimation(
            self.transformation_animation.texture, 10, 0.83
        )
        self.break_started = False
        self.break_animation = SpriteAnimation(self.break_animation.texture, 12, 1.0)
        return True

    def update_state(self, dt):
        if self.state == "NORMAL":
            return
        self.state_timer -= dt
        if self.state == "TRANSFORMACAO":
            self.transformation_animation.update(dt)
            if self.state_timer <= 0:
                self.state = "CASULO"
                self.state_timer = self.cocoon_duration
        elif self.state == "CASULO":
            self.aura_animation.update(dt)
            if self.state_timer <= 0.33 and not self.break_started:
                self.break_started = True
            if self.break_started:
                self.break_animation.update(dt)
            if self.state_timer <= 0:
                self.state = "ECLOSAO"
                self.state_timer = self.hatching_duration
        elif self.state == "ECLOSAO":
            self.rebirth_animation.update(dt)
            if self.break_started and not self.break_animation.finished:
                self.break_animation.update(dt)
            if self.state_timer <= 0:
                self.state = "NORMAL"
                self.state_timer = 0.0
                self._anim_time = 0.0

    def update(self, dt, axis):
        if self.state != "NORMAL":
            return
        ax, ay = axis
        self.x += ax * self.speed * self.speed_multiplier * dt
        self.y += ay * self.speed * self.speed_multiplier * dt
        self._clamp_to_arena()
        target_tilt = -ax * 0.35
        self.tilt += (target_tilt - self.tilt) * min(1.0, 10 * dt)
        self._anim_time += dt

    def _clamp_to_arena(self):
        # Mantém a hitbox dentro da borda elíptica da ilha.
        rx = max(1.0, config.BUTTERFLY_ARENA_RADIUS_X - self.radius)
        ry = max(1.0, config.BUTTERFLY_ARENA_RADIUS_Y - self.radius)
        nx = (self.x - config.ARENA_CENTER_X) / rx
        ny = (self.y - config.ARENA_CENTER_Y) / ry
        distance = math.hypot(nx, ny)
        if distance > 1.0:
            self.x = config.ARENA_CENTER_X + (self.x - config.ARENA_CENTER_X) / distance
            self.y = config.ARENA_CENTER_Y + (self.y - config.ARENA_CENTER_Y) / distance

    @property
    def frame(self):
        i = int(self._anim_time * config.WING_FPS) % len(self.FRAME_SEQUENCE)
        return self.FRAME_SEQUENCE[i]

    def draw(self, renderer, butterfly_texture, cocoon_texture, frames=4):
        s = config.BUTTERFLY_DRAW_SIZE
        uv = (self.frame / frames, 0.0, 1.0 / frames, 1.0)
        tint = self.tint

        if self.state == "TRANSFORMACAO":
            renderer.draw_quad(self.x, self.y, s, s, angle=self.tilt,
                               texture=butterfly_texture, uv_rect=uv, color=tint)
            self.transformation_animation.draw(renderer, self.x, self.y, s * 2, s * 2)
        elif self.state == "CASULO":
            self.aura_animation.draw(renderer, self.x, self.y, s * 2, s * 2)
            renderer.draw_quad(self.x, self.y, s, s, texture=cocoon_texture, color=tint)
            if self.break_started:
                self.break_animation.draw(renderer, self.x, self.y, s * 2, s * 2)
        elif self.state == "ECLOSAO":
            self.rebirth_animation.draw(renderer, self.x, self.y, s * 2, s * 2)
            if not self.break_animation.finished:
                self.break_animation.draw(renderer, self.x, self.y, s * 2, s * 2)
            renderer.draw_quad(self.x, self.y, s, s, angle=self.tilt,
                               texture=butterfly_texture, uv_rect=uv, color=tint)
        else:
            renderer.draw_quad(self.x, self.y, s, s, angle=self.tilt,
                               texture=butterfly_texture, uv_rect=uv, color=tint)
