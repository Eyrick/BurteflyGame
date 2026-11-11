"""Telas de vitória, derrota e conquistas."""


class Screens:
    def __init__(self, text):
        self.text = text

    def draw_victory(self, stats):
        self.text.draw("VITÓRIA!", 0, 120, 64, color=(0.5, 1, 0.6, 1))
        self.text.draw(f"Pontuação final: {stats.score}", 0, 40, 28)
        self.text.draw("R - Jogar novamente   |   ESC - Menu", 0, -60, 22)
        # TODO (Etapa 8): listar conquistas desbloqueadas.

    def draw_defeat(self, stats):
        self.text.draw("DERROTA", 0, 120, 64, color=(1, 0.4, 0.4, 1))
        self.text.draw(f"Pontuação: {stats.score}", 0, 40, 28)
        self.text.draw("R - Reiniciar   |   ESC - Menu", 0, -60, 22)

    def draw_achievements(self, achievements):
        self.text.draw("CONQUISTAS", 0, 220, 48, color=(1, 0.8, 0.4, 1))
        self.text.draw("(Etapa 8) Em construção", 0, 100, 24)
        self.text.draw("ESC - Voltar", 0, -300, 20)
