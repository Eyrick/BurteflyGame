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


    def draw_configurations(self):
        self._draw_simple_panel("CONFIGURAÇÕES",
                                "Os controles de áudio serão adicionados na Parte 3.",
                                "ESC - Voltar ao menu")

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
