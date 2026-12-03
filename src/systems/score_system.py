"""Pontuação baseada no tempo em que o jogador realmente se movimenta."""


class ScoreSystem:
    # 10 pontos por segundo em movimento. Parado não gera pontos.
    PER_SECOND = 10
    WAVE_COMPLETE = 200
    BOOST_COLLECTED = 100
    VICTORY = 1000

    def __init__(self):
        self._fractional_points = 0.0

    def update(self, dt, is_moving, stats):
        """Acumula pontos apenas enquanto a posição do jogador muda."""
        if not is_moving or dt <= 0:
            return 0

        stats.moving_time += dt
        self._fractional_points += self.PER_SECOND * dt
        points = int(self._fractional_points)
        if points:
            stats.score += points
            self._fractional_points -= points
        return points

    def add_wave_bonus(self, stats):
        stats.score += self.WAVE_COMPLETE

    def add_boost_bonus(self, stats):
        stats.score += self.BOOST_COLLECTED

    def add_victory_bonus(self, stats):
        stats.score += self.VICTORY
