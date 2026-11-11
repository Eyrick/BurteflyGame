"""Estados do jogo e dados da partida."""
from dataclasses import dataclass
from enum import Enum, auto
from src import config


class State(Enum):
    MENU = auto()
    ACHIEVEMENTS = auto()
    PLAYING = auto()
    VICTORY = auto()
    DEFEAT = auto()


@dataclass
class MatchStats:
    lives: int = config.INITIAL_LIVES
    score: int = 0
    boosts_spawned: int = 0
    boosts_collected: int = 0
