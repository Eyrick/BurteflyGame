"""Conquistas persistentes do Butterfly Escape."""
import json
from src import config

SAVE_FILE = config.SAVES_DIR / "achievements.json"

# Chave: (nome exibido, descrição, critério)
ACHIEVEMENTS = {
    "first_flight": (
        "Primeiro Voo",
        "Acumule 10 segundos em movimento.",
    ),
    "long_flight": (
        "Voo Persistente",
        "Acumule 60 segundos em movimento em uma partida.",
    ),
    "untouched": (
        "Asas Intactas",
        "Vença uma partida sem receber nenhum hit.",
    ),
    "survivor": (
        "Sobrevivente",
        "Complete as 10 ondas.",
    ),
    "high_score": (
        "Grande Pontuador",
        "Alcance 5.000 pontos em uma partida.",
    ),
}


class AchievementSystem:
    def __init__(self):
        self.unlocked = set()
        self.newly_unlocked = []
        self.load()

    def load(self):
        try:
            data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
            if isinstance(data, list):
                self.unlocked = set(data) & set(ACHIEVEMENTS)
            else:
                self.unlocked = set()
        except (OSError, ValueError, TypeError):
            self.unlocked = set()

    def save(self):
        config.SAVES_DIR.mkdir(parents=True, exist_ok=True)
        SAVE_FILE.write_text(
            json.dumps(sorted(self.unlocked), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def unlock(self, achievement_id):
        if achievement_id not in ACHIEVEMENTS or achievement_id in self.unlocked:
            return False
        self.unlocked.add(achievement_id)
        self.newly_unlocked.append(achievement_id)
        self.save()
        return True

    def update(self, stats, victory=False):
        """Verifica critérios. Conquistas já desbloqueadas não são repetidas."""
        if stats.moving_time >= 10:
            self.unlock("first_flight")
        if stats.moving_time >= 60:
            self.unlock("long_flight")
        if stats.score >= 5000:
            self.unlock("high_score")
        if stats.waves_completed >= 10:
            self.unlock("survivor")
        if victory and stats.hits_taken == 0:
            self.unlock("untouched")

    def consume_notifications(self):
        """Retorna e limpa a lista de conquistas recém-desbloqueadas."""
        result = list(self.newly_unlocked)
        self.newly_unlocked.clear()
        return result

    def get_all(self):
        return [
            {
                "id": key,
                "name": value[0],
                "description": value[1],
                "unlocked": key in self.unlocked,
            }
            for key, value in ACHIEVEMENTS.items()
        ]
