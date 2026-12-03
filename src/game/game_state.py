"""Estados do jogo e dados acumulados durante uma partida."""
from dataclasses import dataclass
from enum import Enum, auto
from src import config


class State(Enum):
    MENU = auto()
    ACHIEVEMENTS = auto()
    CONFIGURATIONS = auto()
    CREDITS = auto()
    PLAYING = auto()
    VICTORY = auto()
    DEFEAT = auto()


@dataclass
class MatchStats:
    lives: int = config.INITIAL_LIVES
    score: int = 0
    boosts_spawned: int = 0
    boosts_collected: int = 0
    hits_taken: int = 0
    moving_time: float = 0.0
    distance_moved: float = 0.0
    waves_completed: int = 0
    victory_bonus_awarded: bool = False
