"""HUD da partida, com indicação do modo cooperativo."""
from src import config


class HUD:
    def __init__(self, text):
        self.text = text

    def draw(self, stats, waves, player_count=1):
        top = config.WORLD_HALF_H - 30
        self.text.draw(f"VIDAS COMPARTILHADAS: {stats.lives}",
                       -config.WORLD_HALF_W + 20, top, 19, align="left")
        self.text.draw(f"ONDA {waves.index + 1}/{config.TOTAL_WAVES}", 0, top, 20)
        self.text.draw(f"PONTOS: {stats.score}",
                       config.WORLD_HALF_W - 20, top, 20, align="right")
        if player_count == 2:
            self.text.draw("COOP | P1: WASD  -  P2: SETAS", 0, top - 30, 16,
                           color=(0.76, 0.85, 1.0, 1))
        self.text.draw(f"{max(0, int(waves.time_left) + 1)} s",
                       0, top - (52 if player_count == 2 else 28), 18,
                       color=(0.8, 0.8, 1, 1))
        w, y = 300.0, -config.WORLD_HALF_H + 22
        r = waves.progress
        self.text.renderer.draw_quad(0, y, w, 8, color=(0.2, 0.2, 0.3, 1))
        self.text.renderer.draw_quad(-w / 2 + w * r / 2, y,
                                     max(w * r, 0.001), 8,
                                     color=(0.6, 0.4, 1, 1))
