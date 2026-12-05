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
        self.x, self.y = config.ARENA_CENTER_X, config.ARENA_CENTER_Y
        self.radius = config.ORB_RADIUS
        self._time = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self._movement_started = False
        self._direction_timer = 0.0
        self._next_direction_change = random.uniform(1.5, 3.0)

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

        if pattern == "spiral":
            return self._shoot_spiral(projectile_count)

        if pattern == "mixed":
            return self._shoot_mixed(projectile_count)

        if pattern == "chaotic":
            return self._shoot_chaotic(projectile_count)

        if pattern == "final":
            return self._shoot_final(projectile_count)

        return self._shoot_random(projectile_count)



    def _shoot_random(self, projectile_count):
        projectiles = []

        if projectile_count <= 0:
            return projectiles

        speed = self.PROJECTILE_SPEED
        projectile_radius = 8.0

        # Espaçamento mínimo entre os projéteis.
        minimum_spacing = projectile_radius * 2 + 1

        # Permite pequenas variações nos ângulos,
        # mantendo espaço suficiente entre os disparos.
        average_angle = (2 * math.pi) / projectile_count
        minimum_angle = average_angle * 0.75

        # Calcula a distância necessária para os
        # projéteis nascerem sem sobreposição.
        spawn_distance = max(
            self.radius + projectile_radius + 2,
            minimum_spacing / (2 * math.sin(minimum_angle / 2))
        )

        # Distribui aleatoriamente os espaços angulares.
        remaining_angle = 2 * math.pi - (
            minimum_angle * projectile_count
        )

        random_weights = [
            random.uniform(0.5, 1.5)
            for _ in range(projectile_count)
        ]

        total_weight = sum(random_weights)

        gaps = [
            minimum_angle + remaining_angle * (weight / total_weight)
            for weight in random_weights
        ]

        # Cada disparo começa com uma orientação aleatória.
        angle = random.uniform(0, 2 * math.pi)

        for gap in gaps:

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            spawn_x = self.x + math.cos(angle) * spawn_distance
            spawn_y = self.y + math.sin(angle) * spawn_distance

            projectile = Projectile(
                spawn_x,
                spawn_y,
                vx,
                vy
            )

            projectiles.append(projectile)

            angle += gap

        return projectiles




    
    def _shoot_radial(self, projectile_count):
        projectiles = []
        speed = self.PROJECTILE_SPEED
        projectile_radius = 8.0

        minimum_spacing = projectile_radius * 2 + 1

        spawn_distance = max(
            self.radius + projectile_radius + 2,
            (projectile_count * minimum_spacing) / (2 * math.pi)
        )

        rotation = self._time * self.RADIAL_ROTATION_SPEED

        for i in range(projectile_count):

            angle = (
                (2 * math.pi / projectile_count) * i
                + rotation
            )

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            spawn_x = self.x + math.cos(angle) * spawn_distance
            spawn_y = self.y + math.sin(angle) * spawn_distance

            projectile = Projectile(
                spawn_x,
                spawn_y,
                vx,
                vy
            )

            projectiles.append(projectile)

        return projectiles


    def _shoot_spiral(self, projectile_count, angular_velocity=2.0):
        projectiles = []

        if projectile_count <= 0:
            return projectiles

        speed = self.PROJECTILE_SPEED
        spawn_distance = self.radius + 10

        # Faz cada disparo começar com uma orientação diferente.
        rotation = self._time * 0.8

        for i in range(projectile_count):
            angle = (
                (2 * math.pi / projectile_count) * i
                + rotation
            )

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            spawn_x = self.x + math.cos(angle) * spawn_distance
            spawn_y = self.y + math.sin(angle) * spawn_distance

            projectile = Projectile(
                spawn_x,
                spawn_y,
                vx,
                vy,
                angular_velocity=angular_velocity
            )

            projectiles.append(projectile)

        return projectiles

    def _shoot_mixed(self, projectile_count):
        if projectile_count <= 0:
            return []

        radial_count = (projectile_count + 1) // 2
        spiral_count = projectile_count - radial_count

        clockwise_count = (spiral_count + 1) // 2
        counter_count = spiral_count - clockwise_count

        projectiles = []

        projectiles.extend(
            self._shoot_radial(radial_count)
        )

        projectiles.extend(
            self._shoot_spiral(
                clockwise_count,
                angular_velocity=2.0
            )
        )

        projectiles.extend(
            self._shoot_spiral(
                counter_count,
                angular_velocity=-2.0
            )
        )

        return projectiles

    def _shoot_chaotic(self, projectile_count):
        if projectile_count <= 0:
            return []

        projectiles = self._shoot_random(projectile_count)

        # Cada projétil recebe uma rotação diferente.
        for projectile in projectiles:
            direction = random.choice([-1, 1])

            projectile.angular_velocity = (
                direction * random.uniform(2.5, 4.0)
            )

        return projectiles

    def _shoot_final(self, projectile_count):
        if projectile_count <= 0:
            return []

        radial_count = (projectile_count + 2) // 3
        spiral_total = (projectile_count + 1) // 3
        random_count = projectile_count - radial_count - spiral_total

        clockwise_count = (spiral_total + 1) // 2
        counter_count = spiral_total - clockwise_count

        projectiles = []

        # Grupo radial.
        projectiles.extend(
            self._shoot_radial(radial_count)
        )

        # Espiral rápida no sentido horário.
        projectiles.extend(
            self._shoot_spiral(
                clockwise_count,
                angular_velocity=4.0
            )
        )

        # Espiral rápida no sentido anti-horário.
        projectiles.extend(
            self._shoot_spiral(
                counter_count,
                angular_velocity=-4.0
            )
        )

        # Rajada aleatória.
        projectiles.extend(
            self._shoot_random(random_count)
        )

        return projectiles

    def _shoot_intense(self, projectile_count):
        if projectile_count <= 0:
            return []

        # Divide os disparos em três grupos.
        radial_count = (projectile_count + 2) // 3
        spiral_count = (projectile_count + 1) // 3
        random_count = projectile_count - radial_count - spiral_count

        projectiles = []

        # Disparos radiais.
        projectiles.extend(
            self._shoot_radial(radial_count)
        )

        # Espirais com rotação mais intensa.
        projectiles.extend(
            self._shoot_spiral(
                spiral_count,
                angular_velocity=3.0
            )
        )

        # Disparos aleatórios.
        projectiles.extend(
            self._shoot_random(random_count)
        )

        return projectiles

    
    def _update_movement(self, dt, wave_index):
        # O movimento começa a partir da quinta onda (índice 4).
        if wave_index < 4:
            return

        # Sorteia a primeira direção.
        if not self._movement_started:
            angle = random.uniform(0, 2 * math.pi)

            self.vx = math.cos(angle) * self.ORB_SPEED
            self.vy = math.sin(angle) * self.ORB_SPEED

            self._movement_started = True

        # Controla o tempo até a próxima mudança de direção.
        self._direction_timer += dt

        if self._direction_timer >= self._next_direction_change:

            # Escolhe uma nova direção aleatória.
            angle = random.uniform(0, 2 * math.pi)

            # Também varia um pouco a velocidade.
            speed = self.ORB_SPEED * random.uniform(0.75, 1.25)

            self.vx = math.cos(angle) * speed
            self.vy = math.sin(angle) * speed

            # Reinicia o temporizador.
            self._direction_timer = 0.0
            self._next_direction_change = random.uniform(1.5, 3.0)

        # Atualiza a posição.
        self.x += self.vx * dt
        self.y += self.vy * dt

        # Ricochete na borda elíptica da superfície da ilha.
        rx = max(1.0, config.ARENA_RADIUS_X - self.radius)
        ry = max(1.0, config.ARENA_RADIUS_Y - self.radius)
        dx = self.x - config.ARENA_CENTER_X
        dy = self.y - config.ARENA_CENTER_Y
        nx = dx / rx
        ny = dy / ry
        normalized_distance = math.hypot(nx, ny)

        if normalized_distance > 1.0:
            # Normal geométrica da elipse (gradiente da equação implícita).
            normal_x = dx / (rx * rx)
            normal_y = dy / (ry * ry)
            normal_length = math.hypot(normal_x, normal_y) or 1.0
            normal_x /= normal_length
            normal_y /= normal_length

            dot_product = self.vx * normal_x + self.vy * normal_y
            if dot_product > 0:
                self.vx -= 2 * dot_product * normal_x
                self.vy -= 2 * dot_product * normal_y

            # Recoloca o orbe ligeiramente para dentro da borda.
            self.x = config.ARENA_CENTER_X + dx / normalized_distance
            self.y = config.ARENA_CENTER_Y + dy / normalized_distance


    def draw(self, renderer, texture):
        # O antigo orbe luminoso agora é uma criatura de sombra com brilho violeta.
        pulse = 1.0 + 0.045 * math.sin(self._time * 4)
        size = self.radius * 2.8 * pulse
        renderer.draw_quad(
            self.x, self.y, size, size,
            color=(1.0, 1.0, 1.0, 1.0),
            texture=texture,
        )
