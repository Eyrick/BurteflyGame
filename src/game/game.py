"""Loop principal e máquina de estados."""
import glfw
from src import config
from src.graphics.renderer import Renderer
from src.graphics.text import TextRenderer
from src.graphics.texture import Texture
from src.game.input import Input
from src.game.game_state import State, MatchStats
from src.game.wave_manager import WaveManager
from src.entities.butterfly import Butterfly
from src.entities.energy_orb import EnergyOrb
from src.systems.particle_system import ParticleSystem
from src.systems.achievement_system import AchievementSystem
from src.ui.menu import Menu
from src.ui.hud import HUD
from src.ui.screens import Screens
from src.systems.collision_system import (
    resolve_projectile_collisions,
    check_butterfly_collision
)


class Game:
    def __init__(self):
        if not glfw.init():
            raise RuntimeError("Falha ao iniciar GLFW")
        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
        glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
        glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, glfw.TRUE)   # necessário no macOS
        glfw.window_hint(glfw.RESIZABLE, glfw.FALSE)
        self.window = glfw.create_window(config.WINDOW_WIDTH, config.WINDOW_HEIGHT,
                                         config.WINDOW_TITLE, None, None)
        if not self.window:
            glfw.terminate()
            raise RuntimeError("Falha ao criar janela OpenGL 3.3")
        glfw.make_context_current(self.window)
        glfw.swap_interval(1)

        self.renderer = Renderer()
        self.text = TextRenderer(self.renderer)
        self.input = Input(self.window)

        tex = config.TEXTURES_DIR                                     # [R06] >= 2 texturas
        self.tex_butterfly = Texture.from_file(tex / "butterfly_morpho_sheet.png")
        self.tex_orb = Texture.from_file(tex / "orb.png")
        self.tex_projectile = Texture.from_file(tex / "projectile.png")
        self.tex_cocoon = Texture.from_file(tex / "cocoon.png")


        # Texturas dos efeitos mágicos
        effects = tex / "effects"

        self.tex_cocoon_transformation = Texture.from_file(
            effects / "cocoon_transformation.png"
        )

        self.tex_cocoon_aura = Texture.from_file(
            effects / "cocoon_aura.png"
        )

        self.tex_cocoon_break = Texture.from_file(
            effects / "cocoon_break.png"
        )

        self.tex_butterfly_rebirth = Texture.from_file(
            effects / "butterfly_rebirth.png"
        )

        self.tex_magical_particle = Texture.from_file(
            effects / "magical_particle.png"
        )

        self.tex_magical_glow = Texture.from_file(
            effects / "magical_glow.png"
        )


        self.menu, self.hud, self.screens = Menu(self.text), HUD(self.text), Screens(self.text)
        self.achievements = AchievementSystem()
        self.state = State.MENU
        self.reset_match()

    # --- [R14] Reinício: recria todo o estado da partida
    def reset_match(self):
        self.stats = MatchStats()
        self.waves = WaveManager()

        self.waves.index =3

        self.butterfly = Butterfly()
        self.butterfly.set_effect_textures(
            transformation=self.tex_cocoon_transformation,
            aura=self.tex_cocoon_aura,
            cocoon_break=self.tex_cocoon_break,
            rebirth=self.tex_butterfly_rebirth
        )
        self.orb = EnergyOrb()
        self.particles = ParticleSystem()
        self.projectiles = []

    def run(self):
        last = glfw.get_time()
        while not glfw.window_should_close(self.window):
            now = glfw.get_time()
            dt = min(now - last, 0.05)      # limita dt (evita saltos ao arrastar a janela)
            last = now
            glfw.poll_events()
            self.input.update()
            self.update(dt)
            self.draw()
            glfw.swap_buffers(self.window)
        self.shutdown()

    def update(self, dt):
        inp, s = self.input, self.state
        if s == State.MENU:
            if inp.pressed(glfw.KEY_ENTER):
                self.reset_match()
                self.state = State.PLAYING
            elif inp.pressed(glfw.KEY_C):
                self.state = State.ACHIEVEMENTS
            elif inp.pressed(glfw.KEY_ESCAPE):
                glfw.set_window_should_close(self.window, True)
        elif s == State.ACHIEVEMENTS:
            if inp.pressed(glfw.KEY_ESCAPE):
                self.state = State.MENU
        elif s == State.PLAYING:
            if inp.pressed(glfw.KEY_ESCAPE):
                self.state = State.MENU
            elif inp.pressed(glfw.KEY_R):
                self.reset_match()
            else:
                self.update_playing(dt)
        else:  # VICTORY / DEFEAT
            if inp.pressed(glfw.KEY_R):
                self.reset_match()
                self.state = State.PLAYING
            elif inp.pressed(glfw.KEY_ESCAPE):
                self.state = State.MENU

    def update_playing(self, dt):
        self.waves.update(dt)
        self.butterfly.update(dt, self.input.move_axis())
        self.butterfly.update_state(dt)

        
        should_shoot = self.orb.update(
            dt,
            self.waves.index,
            wave_config=self.waves.config
            )
        
        if should_shoot:
            new_projectiles = self.orb.shoot(
                self.waves.config.projectiles,
                pattern=self.waves.config.pattern
            )
            self.projectiles.extend(new_projectiles)
        self.particles.update(dt)

        for projectile in self.projectiles:
            projectile.update(dt)
        
        resolve_projectile_collisions(self.projectiles)

        for projectile in self.projectiles:
            if projectile.alive and check_butterfly_collision(
                self.butterfly, projectile
            ):
                if self.butterfly.take_damage():
                    print("A borboleta entrou no casulo!")

                projectile.alive = False

        self.projectiles = [
            projectile for projectile in self.projectiles
            if projectile.alive
        ]
        # TODO Etapa 4: disparos / projéteis | Etapa 5: colisões e vidas
        # TODO Etapa 7: Speed Boost | Etapa 8: pontuação
        if self.stats.lives <= 0:
            self.state = State.DEFEAT
        elif self.waves.finished:
            self.state = State.VICTORY

    def draw_arena(self):
        r = self.renderer
        r.draw_circle(0, 0, config.ARENA_RADIUS, color=(0.09, 0.07, 0.17, 1))      # [R01]
        r.draw_ring(0, 0, config.ARENA_RADIUS + 6, color=(0.55, 0.4, 1.0, 1))

    def draw(self):
        fb_w, fb_h = glfw.get_framebuffer_size(self.window)
        self.renderer.begin_frame(fb_w, fb_h)
        s = self.state
        if s == State.MENU:
            self.menu.draw()
        elif s == State.ACHIEVEMENTS:
            self.screens.draw_achievements(self.achievements)
        elif s == State.PLAYING:
            self.draw_arena()
            self.orb.draw(self.renderer, self.tex_orb)
            for p in self.projectiles:
                p.draw(self.renderer, self.tex_projectile)
            self.butterfly.draw(
                self.renderer,
                self.tex_butterfly,
                self.tex_cocoon
            )
            self.particles.draw(self.renderer, self.tex_projectile)
            self.hud.draw(self.stats, self.waves)
        elif s == State.VICTORY:
            self.screens.draw_victory(self.stats)
        elif s == State.DEFEAT:
            self.screens.draw_defeat(self.stats)

    def shutdown(self):
        glfw.terminate()
