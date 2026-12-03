"""Telas de vitória, derrota e conquistas."""


class Screens:
    def __init__(self, text):
        self.text = text

    def draw_victory(self, stats):
        self.text.draw("VITÓRIA!", 0, 120, 64, color=(0.5, 1, 0.6, 1))
        self.text.draw(f"Pontuação final: {stats.score}", 0, 40, 28)
        self.text.draw(f"Tempo em movimento: {int(stats.moving_time)} s", 0, 0, 22)
        self.text.draw("R - Jogar novamente   |   ESC - Menu", 0, -80, 22)

    def draw_defeat(self, stats):
        self.text.draw("DERROTA", 0, 120, 64, color=(1, 0.4, 0.4, 1))
        self.text.draw(f"Pontuação: {stats.score}", 0, 40, 28)
        self.text.draw(f"Hits recebidos: {stats.hits_taken}", 0, 0, 22)
        self.text.draw("R - Reiniciar   |   ESC - Menu", 0, -80, 22)

    def draw_achievements(self, achievements):
        self.text.draw("CONQUISTAS", 0, 220, 48, color=(1, 0.8, 0.4, 1))
        items = achievements.get_all()
        start_y = 140
        for index, item in enumerate(items):
            y = start_y - index * 58
            if item["unlocked"]:
                status = "[DESBLOQUEADA]"
                color = (0.5, 1.0, 0.6, 1)
            else:
                status = "[BLOQUEADA]"
                color = (0.65, 0.65, 0.72, 1)
            self.text.draw(f'{item["name"]} {status}', 0, y, 22, color=color)
            self.text.draw(item["description"], 0, y - 25, 16, color=(0.8, 0.8, 0.85, 1))
        self.text.draw("ESC - Voltar", 0, -300, 20)
