"""Esfera de energia: dispara projéteis (Etapa 4)."""
import math
from src import config
from entities.projectile import Projectile
import random


class EnergyOrb:
    PROJECTILE_SPEED = 220.0
    RADIAL_ROTATION_SPEED = 1.5
    ORB_SPEED = 90.0

    def __init__(self):
        self.x, self.y = 0.0, 0.0
        self.radius = config.ORB_RADIUS
        self._time = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self._movement_started = False

        self._shot_cooldown = 0.0
        # TODO (Etapa 4): velocidade, ricochete, direção aleatória (ondas 4-10),
        # timer de disparo e geração de projéteis por padrão.

    def update(self, dt, wave_index=0, wave_config=None):
        self._time += dt
        self._update_movement(dt, wave_index)
        self._shot_cooldown = max(0.0, self._shot_cooldown - dt)

        if wave_config is None:
            return False
        if self._shot_cooldown > 0:
            return False

        self._shot_cooldown = wave_config.interval

        return True

    
    def shoot(self, projectile_count, pattern="random"):
        if pattern == "radial":
            return self._shoot_radial(projectile_count)

        # Por enquanto, qualquer padrão ainda não implementado
        # utiliza o disparo aleatório.
        return self._shoot_random(projectile_count)


    def _shoot_random(self, projectile_count):
        projectiles = []
        speed = self.PROJECTILE_SPEED

        for i in range(projectile_count):
            angle = random.uniform(0, 2 * math.pi)

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            projectile = Projectile(
                self.x,
                self.y,
                vx,
                vy
            )

            projectiles.append(projectile)

        return projectiles


    def _shoot_radial(self, projectile_count):
        projectiles = []
        speed = self.PROJECTILE_SPEED

        rotation = self._time * self.RADIAL_ROTATION_SPEED

        for i in range(projectile_count):
            angle = (2 * math.pi / projectile_count) * i + rotation

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            projectile = Projectile(
                self.x,
                self.y,
                vx,
                vy
            )

            projectiles.append(projectile)

        return projectiles


    def _update_movement(self, dt, wave_index):
        if wave_index < 3:
            return
        if not self._movement_started:
            angle = random.uniform(0, 2 * math.pi)
            self.vx = math.cos(angle) * self.ORB_SPEED
            self.vy = math.sin(angle) * self.ORB_SPEED
            self._movement_started = True

        self.x += self.vx * dt
        self.y += self.vy * dt

        distance = math.hypot(self.x, self.y)
        max_distance = config.ARENA_RADIUS - self.radius
        
        if distance > max_distance:
            normal_x = self.x / distance
            normal_y = self.y / distance
            
            dot_product = self.vx * normal_x + self.vy * normal_y
            
            self.vx -= 2 * dot_product * normal_x
            self.vy -= 2 * dot_product * normal_y

            self.x = normal_x * max_distance
            self.y = normal_y * max_distance

    def draw(self, renderer, texture):
        pulse = 1.0 + 0.08 * math.sin(self._time * 4)           # [R07] animação por escala
        size = self.radius * 2.6 * pulse
        renderer.draw_quad(self.x, self.y, size, size, texture=texture)
