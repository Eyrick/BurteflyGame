"""Menu principal."""
from src import config


class Menu:
    def __init__(self, text):
        self.text = text

    def draw(self):
        t = self.text
        t.draw("BUTTERFLY ESCAPE", 0, 230, 54, color=(1.0, 0.78, 0.48, 1))
        t.draw("THE LAST FLIGHT", 0, 174, 28, color=(0.72, 0.68, 0.95, 1))
        t.draw("ENTER - Iniciar jogo solo (WASD)", 0, 55, 23)
        t.draw("2 - Iniciar cooperativo (WASD + setas)", 0, 12, 22,
               color=(0.72, 0.9, 1.0, 1))
        t.draw("C - Conquistas", 0, -32, 22)
        t.draw("F11 - Alternar tela cheia", 0, -72, 19,
               color=(0.72, 0.72, 0.8, 1))
        t.draw("ESC - Sair", 0, -110, 19, color=(0.6, 0.6, 0.7, 1))
        t.draw(config.TEAM_NAME, 0, -240, 22, color=(0.88, 0.78, 0.95, 1))
        t.draw(" | ".join(config.TEAM_MEMBERS), 0, -272, 17,
               color=(0.72, 0.72, 0.8, 1))
