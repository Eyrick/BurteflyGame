"""Tela inicial (R08)."""
from src import config


class Menu:
    def __init__(self, text):
        self.text = text

    def draw(self):
        t = self.text
        t.draw("BUTTERFLY ESCAPE", 0, 220, 54, color=(1.0, 0.7, 0.3, 1))
        t.draw("THE LAST FLIGHT", 0, 160, 30, color=(0.7, 0.6, 1.0, 1))
        t.draw("ENTER - Iniciar partida", 0, 20, 26)
        t.draw("C - Conquistas", 0, -20, 26)
        t.draw("ESC - Sair", 0, -60, 22, color=(0.6, 0.6, 0.7, 1))
        t.draw(config.TEAM_NAME, 0, -240, 22, color=(0.8, 0.8, 0.9, 1))
        t.draw(" | ".join(config.TEAM_MEMBERS), 0, -272, 18, color=(0.7, 0.7, 0.8, 1))
