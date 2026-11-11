"""Conquistas persistentes (Etapa 8): Asas Intactas e Velocidade Máxima."""
import json
from src import config

SAVE_FILE = config.SAVES_DIR / "achievements.json"


class AchievementSystem:
    def __init__(self):
        self.unlocked = set()
        self.load()

    def load(self):
        try:
            self.unlocked = set(json.loads(SAVE_FILE.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            self.unlocked = set()

    def save(self):
        config.SAVES_DIR.mkdir(exist_ok=True)
        SAVE_FILE.write_text(json.dumps(sorted(self.unlocked)), encoding="utf-8")

    # TODO (Etapa 8): avaliar condições ao fim da partida e notificar desbloqueio.
