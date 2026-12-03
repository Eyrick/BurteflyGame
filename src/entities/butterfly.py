"""Jogador: borboleta controlada por WASD/setas."""
import math
from src import config
from src.systems.sprite_animation import SpriteAnimation


class Butterfly:
    FRAME_SEQUENCE = (0, 1, 2, 3, 2, 1)   # ping-pong das asas (spritesheet de 4 quadros)

    def __init__(self):
        self.x, self.y = 0.0, -config.ARENA_RADIUS * 0.5
        self.speed = config.BUTTERFLY_SPEED
        self.speed_multiplier = 1.0          # Speed Boost (Etapa 7) -> 1.5
        self.radius = config.BUTTERFLY_HITBOX_RADIUS
        self.tilt = 0.0
        self._anim_time = 0.0
        
        self.state = "NORMAL"
        self.state_timer = 0.0

        self.cocoon_duration = 3.0
        self.hatching_duration = 1.0

        self.break_started = False

    def set_effect_textures(
        self,
        transformation,
        aura,
        cocoon_break,
        rebirth
    ):
        self.transformation_animation = SpriteAnimation(
            transformation, 10, 0.83
        )

        self.aura_animation = SpriteAnimation(
            aura, 8, 1.0, loop=True
        )

        self.break_animation = SpriteAnimation(
            cocoon_break, 12, 1.0
        )

        self.rebirth_animation = SpriteAnimation(
            rebirth, 12, 1.0
        )

    def take_damage(self):
        if self.state != "NORMAL":
            return False

        self.state = "TRANSFORMACAO"
        self.state_timer = 0.83

        self.transformation_animation = SpriteAnimation(
            self.transformation_animation.texture, 10, 0.83
        )

        self.break_started = False
        self.break_animation = SpriteAnimation(
            self.break_animation.texture, 12, 1.0
        )
        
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

            # Começa a romper o casulo nos últimos 0,33 segundos.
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
        # Enquanto estiver no casulo, não pode se movimentar.
        if self.state != "NORMAL":
            return

        ax, ay = axis
        self.x += ax * self.speed * self.speed_multiplier * dt
        self.y += ay * self.speed * self.speed_multiplier * dt

        self._clamp_to_arena()

        target_tilt = -ax * 0.35
        self.tilt += (target_tilt - self.tilt) * min(1.0, 10 * dt)

        self._anim_time += dt
                            # [R07] animação das asas

    def _clamp_to_arena(self):
        limit = config.ARENA_RADIUS - self.radius
        dist = math.hypot(self.x, self.y)
        if dist > limit:
            self.x, self.y = self.x * limit / dist, self.y * limit / dist

    @property
    def frame(self):
        i = int(self._anim_time * config.WING_FPS) % len(self.FRAME_SEQUENCE)
        return self.FRAME_SEQUENCE[i]

    
   
    
    def draw(self, renderer, butterfly_texture, cocoon_texture, frames=4):
        s = config.BUTTERFLY_DRAW_SIZE

        uv = (self.frame / frames, 0.0, 1.0 / frames, 1.0)

        if self.state == "TRANSFORMACAO":
            renderer.draw_quad(
                self.x, self.y, s, s,
                angle=self.tilt,
                texture=butterfly_texture,
                uv_rect=uv
            )

            self.transformation_animation.draw(
                renderer, self.x, self.y, s * 2, s * 2
            )

        elif self.state == "CASULO":
            self.aura_animation.draw(
                renderer, self.x, self.y, s * 2, s * 2
            )

            renderer.draw_quad(
                self.x, self.y, s, s,
                texture=cocoon_texture
            )

            # Mostra o rompimento nos últimos instantes do casulo.
            if self.break_started:
                self.break_animation.draw(
                    renderer, self.x, self.y, s * 2, s * 2
                )

        elif self.state == "ECLOSAO":
            self.rebirth_animation.draw(
                renderer, self.x, self.y, s * 2, s * 2
            )

            # Continua mostrando o rompimento durante a eclosão.
            if not self.break_animation.finished:
                self.break_animation.draw(
                    renderer, self.x, self.y, s * 2, s * 2
                )

            renderer.draw_quad(
                self.x, self.y, s, s,
                angle=self.tilt,
                texture=butterfly_texture,
                uv_rect=uv
            )

        else:
            renderer.draw_quad(
                self.x, self.y, s, s,
                angle=self.tilt,
                texture=butterfly_texture,
                uv_rect=uv
            )

