"""Loop principal com jogo solo/cooperativo, pontuação, vidas e tela cheia."""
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
from src.systems.score_system import ScoreSystem
from src.systems.achievement_system import AchievementSystem
from src.systems.audio_system import AudioSystem
from src.ui.menu import Menu
from src.ui.hud import HUD
from src.ui.screens import Screens
from src.systems.collision_system import (
    resolve_projectile_collisions,
    check_butterfly_collision,
    separate_butterfly_from_orb
)

class Game:
    def __init__(self):
        if not glfw.init():
            raise RuntimeError("Falha ao iniciar GLFW")
        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
        glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
        glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, glfw.TRUE)
        glfw.window_hint(glfw.RESIZABLE, glfw.TRUE)
        self.window = glfw.create_window(
            config.WINDOW_WIDTH, config.WINDOW_HEIGHT, config.WINDOW_TITLE, None, None
        )
        if not self.window:
            glfw.terminate()
            raise RuntimeError("Falha ao criar janela OpenGL 3.3")
        glfw.make_context_current(self.window)
        glfw.swap_interval(1)

        self.windowed_size = (config.WINDOW_WIDTH, config.WINDOW_HEIGHT)
        self.windowed_pos = (100, 80)
        self.is_fullscreen = False

        self.renderer = Renderer()
        self.text = TextRenderer(self.renderer)
        self.input = Input(self.window)
        self.audio = AudioSystem()
        self._previous_butterfly_states = {}
        self._previous_game_state = self.state if hasattr(self, "state") else State.MENU

        tex = config.TEXTURES_DIR
        self.tex_butterfly = Texture.from_file(tex / "butterfly_morpho_sheet.png")
        self.tex_orb = Texture.from_file(tex / "orb.png")
        self.tex_projectile = Texture.from_file(tex / "projectile.png")
        self.tex_cocoon = Texture.from_file(tex / "cocoon.png")
        ui = tex / "ui"
        self.tex_ui_menu = Texture.from_file(ui / "menu_banner.png")
        self.tex_ui_panel_wide = Texture.from_file(ui / "panel_wide.png")
        self.tex_ui_panel_tall = Texture.from_file(ui / "panel_tall.png")
        self.tex_ui_button = Texture.from_file(ui / "button_frame.png")
        self.tex_butterfly_new = Texture.from_file(ui / "butterfly_badge.png")
        self.tex_ghost_new = Texture.from_file(ui / "ghost_badge.png")
        # Cenário decorativo incorporado do código 2; não altera a física.
        self.tex_galaxy_background = Texture.from_file(tex / "galaxy_background.png")
        self.tex_floating_island = Texture.from_file(tex / "floating_island.png")
        effects = tex / "effects"
        self.tex_cocoon_transformation = Texture.from_file(effects / "cocoon_transformation.png")
        self.tex_cocoon_aura = Texture.from_file(effects / "cocoon_aura.png")
        self.tex_cocoon_break = Texture.from_file(effects / "cocoon_break.png")
        self.tex_butterfly_rebirth = Texture.from_file(effects / "butterfly_rebirth.png")
        self.tex_magical_particle = Texture.from_file(effects / "magical_particle.png")
        self.tex_magical_glow = Texture.from_file(effects / "magical_glow.png")

        self.menu = Menu(self.text, self.tex_ui_menu, self.tex_ui_panel_tall, self.tex_ui_button)
        self.hud = HUD(self.text)
        self.screens = Screens(self.text, self.tex_ui_panel_wide, self.tex_ui_panel_tall, self.tex_ui_button)
        self.achievements = AchievementSystem()
        self.state = State.MENU
        self._previous_game_state = self.state
        self.player_count = 1
        self.reset_match()

    def _new_butterfly(self, x, y, tint):
        butterfly = Butterfly(x=x, y=y, tint=tint)
        butterfly.set_effect_textures(
            transformation=self.tex_cocoon_transformation,
            aura=self.tex_cocoon_aura,
            cocoon_break=self.tex_cocoon_break,
            rebirth=self.tex_butterfly_rebirth,
        )
        return butterfly

    def reset_match(self):
        self.stats = MatchStats()
        self.waves = WaveManager()
        self.butterfly = self._new_butterfly(
            -65 if self.player_count == 2 else 0,
            config.ARENA_CENTER_Y - config.BUTTERFLY_ARENA_RADIUS_Y * 0.5,
            (0.78, 0.88, 1.0, 1.0),
        )
        self.butterfly2 = None
        if self.player_count == 2:
            self.butterfly2 = self._new_butterfly(
                65, config.ARENA_CENTER_Y - config.BUTTERFLY_ARENA_RADIUS_Y * 0.5, (1.0, 0.72, 0.84, 1.0)
            )
        self.orb = EnergyOrb()
        self.particles = ParticleSystem()
        self.projectiles = []
        self._debug_timer = 0.0
        self.score_system = ScoreSystem()

    def toggle_fullscreen(self):
        if not self.is_fullscreen:
            self.windowed_pos = glfw.get_window_pos(self.window)
            self.windowed_size = glfw.get_window_size(self.window)
            monitor = glfw.get_primary_monitor()
            mode = glfw.get_video_mode(monitor)
            glfw.set_window_monitor(
                self.window, monitor, 0, 0, mode.size.width, mode.size.height,
                mode.refresh_rate,
            )
            self.is_fullscreen = True
        else:
            x, y = self.windowed_pos
            width, height = self.windowed_size
            glfw.set_window_monitor(
                self.window, None, x, y, width, height, glfw.DONT_CARE
            )
            self.is_fullscreen = False

    def run(self):
        last = glfw.get_time()
        while not glfw.window_should_close(self.window):
            now = glfw.get_time()
            dt = min(now - last, 0.05)
            last = now
            glfw.poll_events()
            self.input.update()
            if self.input.pressed(glfw.KEY_F11):
                self.toggle_fullscreen()
            self.update(dt)
            self._update_audio_state()
            self.draw()
            glfw.swap_buffers(self.window)
        self.shutdown()

    def update(self, dt):
        inp, state = self.input, self.state
        if state == State.MENU:
            action = self.menu.update(inp, self._mouse_world_position())
            if action == "solo":
                self.player_count = 1
                self.reset_match()
                self.state = State.PLAYING
            elif action == "coop":
                self.player_count = 2
                self.reset_match()
                self.state = State.PLAYING
            elif action == "settings":
                self.state = State.CONFIGURATIONS
            elif action == "achievements":
                self.state = State.ACHIEVEMENTS
            elif action == "credits":
                self.state = State.CREDITS
            elif action == "quit":
                glfw.set_window_should_close(self.window, True)
        elif state == State.CONFIGURATIONS:
            action = self.screens.update_configurations(
                inp, self.audio, self._mouse_world_position()
            )
            if action == "back":
                self.state = State.MENU
        elif state in (State.ACHIEVEMENTS, State.CREDITS):
            if inp.pressed(glfw.KEY_ESCAPE):
                self.state = State.MENU
        elif state == State.PLAYING:
            if inp.pressed(glfw.KEY_ESCAPE):
                self.state = State.MENU
            elif inp.pressed(glfw.KEY_R):
                self.reset_match()
            else:
                if inp.pressed(glfw.KEY_F5):
                    # Atalho temporário: iniciar diretamente na wave 8.
                    self.waves.index = 9
                    self.waves.time_left = self.waves.config.duration
                    self.waves.wave_just_ended = False
                    self.projectiles.clear()

                self.update_playing(dt)
        else:
            if inp.pressed(glfw.KEY_R):
                self.reset_match()
                self.state = State.PLAYING
            elif inp.pressed(glfw.KEY_ESCAPE):
                self.state = State.MENU

    def _mouse_world_position(self):
        """Converte coordenadas do cursor para o espaço ortográfico do jogo."""
        cursor_x, cursor_y = glfw.get_cursor_pos(self.window)
        window_w, window_h = glfw.get_window_size(self.window)
        if window_w <= 0 or window_h <= 0:
            return None
        half_w = self.renderer.camera.half_w
        half_h = self.renderer.camera.half_h
        world_x = (cursor_x / window_w * 2.0 - 1.0) * half_w
        world_y = (1.0 - cursor_y / window_h * 2.0) * half_h
        return world_x, world_y

    def _update_audio_state(self):
        """Detecta transições de estado para disparar efeitos uma única vez."""
        butterflies = [self.butterfly]
        if self.butterfly2 is not None:
            butterflies.append(self.butterfly2)
        for index, butterfly in enumerate(butterflies):
            previous = self._previous_butterfly_states.get(index, "NORMAL")
            current = butterfly.state
            if current == "TRANSFORMACAO" and previous != "TRANSFORMACAO":
                self.audio.play("transform")
            elif current == "ECLOSAO" and previous != "ECLOSAO":
                self.audio.play("hatch")
            self._previous_butterfly_states[index] = current

        if self.state == State.VICTORY and self._previous_game_state != State.VICTORY:
            self.audio.set_wing_active(False)
            self.audio.play("victory")
        if self.state != State.PLAYING:
            self.audio.set_wing_active(False)
        self._previous_game_state = self.state

    def update_playing(self, dt):
        self.waves.update(dt)

        if self.waves.wave_just_started and self.waves.index == 9:
            # Recompensa por alcançar a última onda: vidas completas + 1 extra.
            self.stats.lives = 4

        if self.waves.wave_just_ended:
            # Limpa os projéteis restantes antes de iniciar a próxima wave.
            self.projectiles.clear()

            self.audio.play("wave")
            self.stats.waves_completed += 1
            self.score_system.add_wave_bonus(self.stats)

        # Congela a partida durante o aviso de início da onda.
        if self.waves.announcement_active:
            return

        butterflies = [self.butterfly]
        if self.butterfly2 is not None:
            butterflies.append(self.butterfly2)

        moving_this_frame = False
        for index, butterfly in enumerate(butterflies):
            old_x, old_y = butterfly.x, butterfly.y
            axis = self.input.move_axis_p1() if index == 0 else self.input.move_axis_p2()
            butterfly.update(dt, axis)
            butterfly.update_state(dt)
            dx, dy = butterfly.x - old_x, butterfly.y - old_y
            distance = (dx * dx + dy * dy) ** 0.5
            if distance > 0.0001:
                moving_this_frame = True
                self.stats.distance_moved += distance
        self.score_system.update(dt, moving_this_frame, self.stats)
        self.audio.set_wing_active(moving_this_frame)

        should_shoot = self.orb.update(
            dt, self.waves.index, wave_config=self.waves.config
        )
        if should_shoot:
            self.projectiles.extend(self.orb.shoot(
                self.waves.config.projectiles, pattern=self.waves.config.pattern
            ))

        self.particles.update(dt)
        for projectile in self.projectiles:
            projectile.update(dt)
        resolve_projectile_collisions(self.projectiles)

        # Diagnóstico temporário de desempenho.
        self._debug_timer += dt

        if self._debug_timer >= 2.0:
            print(
                f"[DEBUG] Onda: {self.waves.index + 1} | "
                f"Projéteis ativos: {len(self.projectiles)} | "
                f"Partículas: {len(self.particles.particles)}"
            )
            self._debug_timer = 0.0

        for projectile in self.projectiles:
            if not projectile.alive:
                continue
            for butterfly in butterflies:
                if check_butterfly_collision(butterfly, projectile):
                    if butterfly.take_damage():
                        self.audio.play("hit")
                        self.stats.lives = max(0, self.stats.lives - 1)
                        self.stats.hits_taken += 1
                        self.particles.emit(
                            butterfly.x, butterfly.y,
                            color=(1.0, 0.55, 0.75, 1.0), count=14
                        )
                    projectile.alive = False
                    break



        # Colisão entre a borboleta e o orbe central.
        for butterfly in butterflies:
            if check_butterfly_collision(butterfly, self.orb):
                if butterfly.take_damage():
                    separate_butterfly_from_orb(butterfly, self.orb)

                    self.audio.play("hit")
                    self.stats.lives = max(0, self.stats.lives - 1)
                    self.stats.hits_taken += 1
                    self.particles.emit(
                        butterfly.x, butterfly.y,
                        color=(1.0, 0.55, 0.75, 1.0), count=14
                    )

        # Remove projéteis que já foram destruídos ou saíram da arena.
        self.projectiles = [
            projectile for projectile in self.projectiles
            if projectile.alive
        ]

        # Atualiza os critérios durante a partida, preservando o salvamento
        # incremental do sistema de conquistas.
        self.achievements.update(
            self.stats, victory=False, current_wave=self.waves.index + 1
        )

        # Verifica primeiro a derrota para não registrar vitória simultânea.
        if self.stats.lives <= 0:
            self.state = State.DEFEAT
            self.audio.set_wing_active(False)
            return

        if self.waves.finished:
            self.achievements.update(
                self.stats, victory=True, current_wave=self.waves.index + 1
            )
            self.state = State.VICTORY
            self.audio.set_wing_active(False)
            return

    def draw_space_background(self):
        """Desenha o fundo espacial sem interferir na física do jogo."""
        self.renderer.draw_quad(
            0, 0, 1800, 1013,
            texture=self.tex_galaxy_background,
            color=(0.82, 0.82, 0.92, 1.0),
        )

    def draw_arena(self):
        # Mantém a proporção original da arte (1369 x 1013), sem achatá-la.
        # A superfície superior fica centralizada na área de jogo; as rochas
        # inferiores continuam sendo apenas parte visual da ilha.
        island_width = 1200.0
        island_height = island_width * (1013.0 / 1369.0)
        self.renderer.draw_quad(
            0.0, -18.0, island_width, island_height,
            texture=self.tex_floating_island,
        )

    def draw(self):
        fb_w, fb_h = glfw.get_framebuffer_size(self.window)
        self.renderer.begin_frame(fb_w, fb_h)
        self.draw_space_background()
        if self.state == State.MENU:
            self.menu.draw()
        elif self.state == State.ACHIEVEMENTS:
            self.screens.draw_achievements(self.achievements)
        elif self.state == State.CONFIGURATIONS:
            self.screens.draw_configurations(self.audio)
        elif self.state == State.CREDITS:
            self.screens.draw_credits()
        elif self.state == State.PLAYING:
            self.draw_arena()
            self.orb.draw(self.renderer, self.tex_orb)
            for projectile in self.projectiles:
                projectile.draw(self.renderer, self.tex_projectile)
            self.butterfly.draw(self.renderer, self.tex_butterfly, self.tex_cocoon, frames=4)
            if self.butterfly2 is not None:
                self.butterfly2.draw(self.renderer, self.tex_butterfly, self.tex_cocoon, frames=4)
            self.particles.draw(self.renderer, self.tex_projectile)
            self.hud.draw(self.stats, self.waves, self.player_count)
            if self.waves.announcement_active:
                self.text.draw(
                    f"ONDA {self.waves.index + 1}", 0, 0, 58,
                    color=(1.0, 0.9, 0.55, 1.0),
                )
        elif self.state == State.VICTORY:
            self.screens.draw_victory(self.stats)
        elif self.state == State.DEFEAT:
            self.screens.draw_defeat(self.stats)

    def shutdown(self):
        self.audio.stop()
        glfw.terminate()
