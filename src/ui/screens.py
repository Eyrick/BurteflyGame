"""Telas finais e painéis auxiliares."""
from src import config
class Screens:
    def __init__(self, text, panel_wide=None, panel_tall=None, button_texture=None):
        self.text = text
        self.panel_wide = panel_wide
        self.panel_tall = panel_tall
        self.button_texture = button_texture

    def draw_victory(self, stats):
        self.text.draw("VITÓRIA!", 0, 120, 64, color=(0.72, 0.92, 0.75, 1))
        self.text.draw(f"Pontuação final: {stats.score}", 0, 40, 28)
        self.text.draw(f"Tempo em movimento: {int(stats.moving_time)} s", 0, 0, 22)
        self.text.draw("R - Jogar novamente   |   ESC - Menu", 0, -80, 22)

    def draw_defeat(self, stats):
        self.text.draw("DERROTA", 0, 120, 64, color=(0.9, 0.48, 0.52, 1))
        self.text.draw(f"Pontuação: {stats.score}", 0, 40, 28)
        self.text.draw(f"Hits recebidos: {stats.hits_taken}", 0, 0, 22)
        self.text.draw("R - Reiniciar   |   ESC - Menu", 0, -80, 22)


    def update_configurations(self, input_state, audio, mouse_world=None):
        """Atualiza os dois controles de volume sem tocar no loop de gameplay."""
        import glfw

        if input_state.pressed(glfw.KEY_ESCAPE):
            return "back"

        rows = (("music", 65), ("sfx", -25))
        selected = getattr(self, "_audio_selected", 0)
        if input_state.pressed(glfw.KEY_UP) or input_state.pressed(glfw.KEY_DOWN):
            selected = 1 - selected
            self._audio_selected = selected

        changed = False
        if input_state.pressed(glfw.KEY_LEFT):
            self._adjust_audio(audio, selected, -0.05)
            changed = True
        elif input_state.pressed(glfw.KEY_RIGHT):
            self._adjust_audio(audio, selected, 0.05)
            changed = True

        if mouse_world is not None:
            mx, my = mouse_world
            for index, (_name, y) in enumerate(rows):
                if 105 <= mx <= 285 and abs(my - y) <= 22:
                    if input_state.mouse_down():
                        self._audio_selected = index
                        value = max(0.0, min(1.0, (mx - 105) / 180))
                        if index == 0:
                            audio.set_music_volume(value)
                        else:
                            audio.set_sfx_volume(value)
                        changed = True
            if -190 <= my <= -160 and -95 <= mx <= 95 and input_state.mouse_pressed():
                return "back"

        if changed:
            audio.save_settings()
        return None

    @staticmethod
    def _adjust_audio(audio, selected, amount):
        if selected == 0:
            audio.set_music_volume(audio.music_volume + amount)
        else:
            audio.set_sfx_volume(audio.sfx_volume + amount)
        audio.save_settings()

    def draw_configurations(self, audio):
        r = self.text.renderer
        if self.panel_wide:
            r.draw_quad(0, 0, 900, 430, texture=self.panel_wide)
        else:
            r.draw_quad(0, 0, 650, 440, color=(0.025, 0.025, 0.075, 0.96))
            r.draw_ring(0, 0, 215, color=(0.48, 0.39, 0.62, 1))
        self.text.draw("CONFIGURAÇÕES DE ÁUDIO", 0, 145, 34,
                       color=(0.94, 0.86, 0.73, 1))
        self.text.draw("MÚSICA", -235, 65, 22, align="left",
                       color=(0.88, 0.84, 0.94, 1))
        self.text.draw("EFEITOS SONOROS", -235, -25, 22, align="left",
                       color=(0.88, 0.84, 0.94, 1))
        selected = getattr(self, "_audio_selected", 0)
        for index, (value, y) in enumerate(((audio.music_volume, 65), (audio.sfx_volume, -25))):
            r.draw_quad(195, y, 180, 8, color=(0.19, 0.16, 0.28, 1))
            r.draw_quad(105 + value * 180, y, max(2, value * 180), 8,
                        color=(0.57, 0.48, 0.75, 1))
            r.draw_circle(105 + value * 180, y, 12,
                          color=(1.0, 0.83, 0.61, 1) if selected == index
                          else (0.83, 0.77, 0.94, 1))
            self.text.draw(f"{round(value * 100)}%", 305, y - 8, 19,
                           color=(0.95, 0.88, 0.75, 1))
        self.text.draw("↑ ↓ selecionar     ← → ajustar     Mouse arrastar", 0, -105, 15,
                       color=(0.69, 0.67, 0.78, 1))
        if self.button_texture:
            r.draw_quad(0, -175, 230, 78, texture=self.button_texture)
        self.text.draw("VOLTAR", 0, -175, 22, color=(1.0, 0.91, 0.78, 1))
        self.text.draw("ESC - Voltar ao menu", 0, -215, 15,
                       color=(0.68, 0.67, 0.77, 1))

    def draw_credits(self):
        self._draw_simple_panel("CRÉDITOS",
                                "Equipe: " + " | ".join(config.TEAM_MEMBERS),
                                config.TEAM_NAME,
                                "ESC - Voltar ao menu")

    def _draw_simple_panel(self, title, *lines):
        r = self.text.renderer
        r.draw_quad(0, 0, 720, 430, color=(0.035, 0.035, 0.085, 0.96))
        r.draw_ring(0, 0, 210, color=(0.62, 0.52, 0.72, 0.9))
        self.text.draw(title, 0, 115, 38, color=(0.92, 0.82, 0.65, 1))
        for i, line in enumerate(lines):
            self.text.draw(line, 0, 20 - i * 48, 19, color=(0.82, 0.81, 0.9, 1))

    def draw_achievements(self, achievements):
        r = self.text.renderer
        if self.panel_tall:
            r.draw_quad(0, 0, 700, 882, texture=self.panel_tall)
        else:
            r.draw_quad(0, 0, 700, 860, color=(0.025, 0.018, 0.075, 0.97))
            r.draw_ring(0, 0, 360, color=(0.52, 0.36, 0.78, 1))

        self.text.draw("RELÍQUIAS DO VOO", 0, 325, 32,
                       color=(0.96, 0.88, 0.72, 1))
        items = achievements.get_all()
        start_y, row_gap = 245, 42
        # Cada sigilo é construído com formas geométricas do renderer:
        # máscaras, asas, cristais e relíquias em uma linguagem mística própria.
        for index, item in enumerate(items):
            y = start_y - index * row_gap
            unlocked = item["unlocked"]
            bright = (0.88, 0.68, 0.43, 1) if unlocked else (0.28, 0.30, 0.43, 1)
            title = (0.96, 0.88, 0.73, 1) if unlocked else (0.52, 0.55, 0.66, 1)
            desc = (0.75, 0.72, 0.84, 1) if unlocked else (0.43, 0.45, 0.55, 1)
            cx = -285
            r.draw_circle(cx, y, 17, color=(0.035, 0.022, 0.09, 0.98))
            r.draw_ring(cx, y, 17, color=bright)
            r.draw_ring(cx, y, 12, color=(0.43, 0.30, 0.66, 0.9) if unlocked
                        else (0.20, 0.22, 0.32, 1))

            sigil = item.get("sigil", "relic")
            core = bright if unlocked else (0.22, 0.24, 0.34, 1)
            if sigil in ("mask", "moth", "cocoon"):
                r.draw_circle(cx, y + 1, 6, color=core)
                r.draw_quad(cx - 3, y + 2, 2, 2, color=(0.04, 0.03, 0.09, 1))
                r.draw_quad(cx + 3, y + 2, 2, 2, color=(0.04, 0.03, 0.09, 1))
                r.draw_quad(cx, y - 5, 8, 1.5, color=core)
                if sigil == "moth":
                    r.draw_quad(cx - 10, y + 4, 7, 2, color=core)
                    r.draw_quad(cx + 10, y + 4, 7, 2, color=core)
            elif sigil in ("star", "crystal", "relic", "crown"):
                r.draw_quad(cx, y, 3, 15, color=core)
                r.draw_quad(cx, y, 13, 3, color=core)
                if sigil in ("crown", "relic"):
                    r.draw_circle(cx, y + 6, 2.5, color=core)
                    r.draw_circle(cx - 6, y - 5, 2, color=core)
                    r.draw_circle(cx + 6, y - 5, 2, color=core)
            elif sigil in ("moon", "sun", "hourglass"):
                r.draw_circle(cx, y, 7, color=core)
                r.draw_circle(cx + (3 if sigil == "moon" else 0), y + 3,
                              6, color=(0.035, 0.022, 0.09, 1))
                if sigil != "moon":
                    r.draw_ring(cx, y, 9, color=core)
            else:
                r.draw_circle(cx, y, 4, color=core)
                r.draw_quad(cx, y, 2, 18, color=core)
                r.draw_quad(cx, y, 18, 2, color=core)
                if sigil == "thorn":
                    r.draw_quad(cx - 7, y + 7, 5, 2, color=core)
                    r.draw_quad(cx + 7, y - 7, 5, 2, color=core)

            r.draw_quad(0, y - 19, 525, 1,
                        color=(0.35, 0.27, 0.52, 0.58))
            self.text.draw(item["name"], -255, y + 5, 15,
                           color=title, align="left")
            self.text.draw(item["description"], -255, y - 11, 11,
                           color=desc, align="left")
            label = "DESPERTA" if unlocked else "SELADA"
            self.text.draw(label, 260, y - 2, 10,
                           color=bright, align="right")

        self.text.draw("ESC  •  VOLTAR", 0, -370, 15,
                       color=(0.88, 0.82, 0.96, 1))
