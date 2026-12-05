"""Controle das 10 ondas (valores de referência do relatório, seções 2.3 e 2.5)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WaveConfig:
    duration: float       # s
    projectiles: int      # por disparo
    interval: float       # s entre disparos
    pattern: str          # nome do padrão (usado na Etapa 4/6)


# Progressão dos ataques: a partir da onda 3, os padrões ficam mais
# variados, com mais projéteis por disparo e intervalos menores.
_PATTERNS = [
    "random",   # Onda 1: introdução
    "spiral",   # Onda 2: variação simples
    "mixed",    # Onda 3: radial + espiral
    "chaotic",  # Onda 4: trajetórias imprevisíveis
    "mixed",    # Onda 5: maior volume de disparos
    "chaotic",  # Onda 6: maior pressão e imprevisibilidade
    "mixed",    # Onda 7: rajadas mais densas
    "chaotic",  # Onda 8: alta frequência
    "chaotic",    # Onda 9: combinação de padrões
    "final",    # Onda 10: ataque máximo
]

_COUNTS = [5, 5, 8, 9, 10, 11, 12, 14, 16, 18]
_INTERVALS = [2.0, 1.8, 1.45, 1.30, 1.15, 1.00, 0.90, 0.80, 0.70, 0.60]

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
        self.wave_just_started = False
        self.announcement_duration = 2.0
        self.announcement_left = self.announcement_duration

    @property
    def announcement_active(self):
        return self.announcement_left > 0.0

    @property
    def config(self):
        return WAVES[self.index]

    @property
    def progress(self):
        return 1.0 - self.time_left / self.config.duration

    def update(self, dt):
        self.wave_just_ended = False
        self.wave_just_started = False
        if self.finished:
            return

        # A contagem da onda fica pausada enquanto o aviso é exibido.
        if self.announcement_left > 0.0:
            self.announcement_left = max(0.0, self.announcement_left - dt)
            return

        self.time_left -= dt
        if self.time_left <= 0:
            self.wave_just_ended = True        # Etapa 8: +200 pontos
            if self.index == len(WAVES) - 1:
                self.finished = True
            else:
                self.index += 1
                self.time_left = WAVES[self.index].duration
                self.announcement_left = self.announcement_duration
                self.wave_just_started = True
