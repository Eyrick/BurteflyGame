"""Conquistas persistentes do Butterfly Escape."""
import json
from src import config

SAVE_FILE = config.SAVES_DIR / "achievements.json"

# Chave: (nome exibido, descrição, sigilo). IDs antigos são mantidos
# para que os desbloqueios já salvos continuem válidos.
ACHIEVEMENTS = {
    "first_flight": ("Primeiro Voo", "Acumule 10 segundos em movimento.", "wing"),
    "long_flight": ("Voo Persistente", "Acumule 60 segundos em movimento em uma partida.", "moth"),
    "untouched": ("Asas Intactas", "Vença uma partida sem receber nenhum hit.", "mask"),
    "survivor": ("Sobrevivente", "Complete as 10 ondas.", "crown"),
    "high_score": ("Grande Pontuador", "Alcance 5.000 pontos em uma partida.", "star"),
    "wayfarer": ("Peregrino do Vazio", "Percorra 1.000 unidades em uma partida.", "compass"),
    "wanderer": ("Passos na Névoa", "Percorra 250 unidades em uma partida.", "footprint"),
    "untiring": ("Pulso Eterno", "Acumule 180 segundos em movimento.", "hourglass"),
    "shard_collector": ("Fragmento Estelar", "Alcance 1.000 pontos em uma partida.", "crystal"),
    "deep_dive": ("Além do Crepúsculo", "Chegue à onda 5.", "moon"),
    "last_light": ("Última Luz", "Chegue à onda 10.", "sun"),
    "scarred": ("Cicatriz de Batalha", "Receba 10 impactos em uma partida.", "thorn"),
    "resilient": ("Vontade de Casulo", "Complete 5 ondas em uma partida.", "cocoon"),
    "score_master": ("Eco Celestial", "Alcance 10.000 pontos em uma partida.", "relic"),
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

    def update(self, stats, victory=False, current_wave=1):
        """Verifica critérios progressivos; desbloqueios são persistidos imediatamente."""
        checks = {
            "first_flight": stats.moving_time >= 10,
            "long_flight": stats.moving_time >= 60,
            "untouched": victory and stats.hits_taken == 0,
            "survivor": stats.waves_completed >= 10,
            "high_score": stats.score >= 5000,
            "wayfarer": stats.distance_moved >= 1000,
            "wanderer": stats.distance_moved >= 250,
            "untiring": stats.moving_time >= 180,
            "shard_collector": stats.score >= 1000,
            "deep_dive": current_wave >= 5,
            "last_light": current_wave >= 10,
            "scarred": stats.hits_taken >= 10,
            "resilient": stats.waves_completed >= 5,
            "score_master": stats.score >= 10000,
        }
        for achievement_id, achieved in checks.items():
            if achieved:
                self.unlock(achievement_id)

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
                "sigil": value[2],
                "unlocked": key in self.unlocked,
            }
            for key, value in ACHIEVEMENTS.items()
        ]
