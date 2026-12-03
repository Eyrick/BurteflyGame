"""Telas finais e painéis auxiliares."""
from src import config
class Screens:
    def __init__(self, text):
        self.text = text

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
        r.draw_quad(0, 0, 650, 440, color=(0.025, 0.025, 0.075, 0.96))
        r.draw_ring(0, 0, 215, color=(0.48, 0.39, 0.62, 1))
        r.draw_ring(0, 0, 207, color=(0.78, 0.66, 0.47, 0.78))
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
        self.text.draw("VOLTAR", 0, -175, 22, color=(1.0, 0.84, 0.64, 1))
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
        # Moldura ornamental original, inspirada na atmosfera gótica de Hollow Knight.
        r.draw_quad(0, 0, 790, 760, color=(0.035, 0.045, 0.085, 0.96))
        r.draw_ring(0, 0, 365, color=(0.36, 0.39, 0.56, 1))
        r.draw_ring(0, 0, 352, color=(0.68, 0.61, 0.43, 0.75))
        for x in (-360, 360):
            for y in (-340, 340):
                r.draw_circle(x, y, 13, color=(0.72, 0.65, 0.46, 1))
                r.draw_circle(x, y, 5, color=(0.06, 0.07, 0.12, 1))

        self.text.draw("MEMÓRIAS DO VOO", 0, 310, 38,
                       color=(0.88, 0.84, 0.72, 1))
        self.text.draw("Conquistas", 0, 274, 17, color=(0.58, 0.64, 0.78, 1))
        items = achievements.get_all()
        start_y = 215
        for index, item in enumerate(items):
            y = start_y - index * 91
            unlocked = item["unlocked"]
            accent = (0.78, 0.69, 0.46, 1) if unlocked else (0.32, 0.36, 0.46, 1)
            title_color = (0.91, 0.87, 0.75, 1) if unlocked else (0.52, 0.55, 0.63, 1)
            r.draw_circle(-315, y + 4, 23, color=(0.08, 0.10, 0.16, 1))
            r.draw_ring(-315, y + 4, 25, color=accent)
            r.draw_circle(-315, y + 4, 7 if unlocked else 4, color=accent)
            r.draw_quad(0, y - 35, 590, 1.5, color=(0.28, 0.31, 0.41, 0.8))
            self.text.draw(item["name"], -275, y + 13, 21,
                           color=title_color, align="left")
            self.text.draw(item["description"], -275, y - 13, 15,
                           color=(0.64, 0.67, 0.75, 1), align="left")
            label = "DESBLOQUEADA" if unlocked else "SELADA"
            self.text.draw(label, 300, y + 2, 12, color=accent, align="right")
        self.text.draw("ESC - Voltar", 0, -330, 18, color=(0.75, 0.75, 0.82, 1))
