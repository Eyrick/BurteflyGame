"""Controle das 10 ondas (valores de referência do relatório, seções 2.3 e 2.5)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WaveConfig:
    duration: float       # s
    projectiles: int      # por disparo
    interval: float       # s entre disparos
    pattern: str          # nome do padrão (usado na Etapa 4/6)


_PATTERNS = ["random", "random", "radial", "radial", "spiral",
             "spiral", "mixed", "mixed", "chaotic", "final"]
_COUNTS = [5, 5, 7, 8, 8, 9, 10, 12, 15, 20]
_INTERVALS = [2.0, 1.8, 1.6, 1.5, 1.3, 1.2, 1.0, 0.9, 0.8, 0.7]

# Duração por faixa: ondas 1-5 = 40s, 6-8 = 60s, 9-10 = 120s.
_DURATIONS = [40, 40, 40, 40, 40, 60, 60, 60, 120, 120]

WAVES = [
    WaveConfig(_DURATIONS[i], _COUNTS[i], _INTERVALS[i], _PATTERNS[i])
    for i in range(10)
]


class WaveManager:
    def __init__(self):
        self.index = 0
        self.time_left = WAVES[0].duration
        self.finished = False      # True ao completar a onda 10 (vitória)
        self.wave_just_ended = False

    @property
    def config(self):
        return WAVES[self.index]

    @property
    def progress(self):
        return 1.0 - self.time_left / self.config.duration

    def update(self, dt):
        self.wave_just_ended = False
        if self.finished:
            return
        self.time_left -= dt
        if self.time_left <= 0:
            self.wave_just_ended = True        # Etapa 8: +200 pontos
            if self.index == len(WAVES) - 1:
                self.finished = True
            else:
                self.index += 1
                self.time_left = WAVES[self.index].duration
                # TODO (Etapa 6): pausa curta + mensagem "ONDA N"
