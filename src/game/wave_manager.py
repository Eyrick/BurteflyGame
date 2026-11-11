"""Controle das 10 ondas (valores de referência do relatório, seções 2.3 e 2.5)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WaveConfig:
    duration: float       # s
    projectiles: int      # por disparo
    interval: float       # s entre disparos
    pattern: str          # nome do padrão (usado na Etapa 4/6)


_PATTERNS = ["radial", "radial_fast", "multi", "radial", "spiral_aimed",
             "spiral_aimed", "mixed", "mixed", "intense", "intense"]
_COUNTS = [5, 7, 9, 10, 12, 14, 16, 18, 20, 22]
_INTERVALS = [2.0, 1.8, 1.6, 1.5, 1.3, 1.2, 1.0, 0.9, 0.8, 0.7]

WAVES = [WaveConfig(30 + 20 * i, _COUNTS[i], _INTERVALS[i], _PATTERNS[i]) for i in range(10)]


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
