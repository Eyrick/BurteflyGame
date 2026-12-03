"""Gerenciador de música e efeitos sonoros (sem interferir no loop de gameplay)."""
from pathlib import Path
import json

try:
    import pygame
except ImportError:  # permite iniciar o jogo mesmo sem o pacote de áudio
    pygame = None


class AudioSystem:
    DEFAULT_MUSIC_VOLUME = 0.55
    DEFAULT_SFX_VOLUME = 0.80

    def __init__(self, audio_dir=None):
        self.audio_dir = Path(audio_dir) if audio_dir else Path(__file__).resolve().parents[2] / "assets" / "audio"
        self.enabled = False
        self.settings_path = Path(__file__).resolve().parents[2] / "saves" / "audio_settings.json"
        self.music_volume = self.DEFAULT_MUSIC_VOLUME
        self.sfx_volume = self.DEFAULT_SFX_VOLUME
        self._load_settings()
        self.sounds = {}
        self.wing_channel = None
        if pygame is None:
            print("Áudio desativado: instale pygame para habilitar música e efeitos.")
            return
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
            pygame.mixer.set_num_channels(16)
            names = {
                "wing": "asas_borboleta.wav",
                "hit": "impacto.wav",
                "transform": "transformacao_casulo.wav",
                "hatch": "eclosao.wav",
                "wave": "onda_concluida.wav",
                "victory": "vitoria.wav",
            }
            for key, filename in names.items():
                self.sounds[key] = pygame.mixer.Sound(str(self.audio_dir / filename))
            pygame.mixer.music.load(str(self.audio_dir / "musica_ambiente.wav"))
            self.wing_channel = pygame.mixer.Channel(0)
            self.enabled = True
            self.set_music_volume(self.music_volume)
            self.set_sfx_volume(self.sfx_volume)
            pygame.mixer.music.play(-1)
        except Exception as exc:
            self.enabled = False
            print(f"Não foi possível inicializar o áudio: {exc}")

    def _load_settings(self):
        """Carrega preferências sem tornar o arquivo obrigatório."""
        try:
            data = json.loads(self.settings_path.read_text(encoding="utf-8"))
            self.music_volume = max(0.0, min(1.0, float(data.get("music", self.music_volume))))
            self.sfx_volume = max(0.0, min(1.0, float(data.get("sfx", self.sfx_volume))))
        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            pass

    def save_settings(self):
        """Persiste os volumes atuais em saves/audio_settings.json."""
        try:
            self.settings_path.parent.mkdir(parents=True, exist_ok=True)
            payload = {"music": self.music_volume, "sfx": self.sfx_volume}
            self.settings_path.write_text(
                json.dumps(payload, indent=4, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except OSError as exc:
            print(f"Não foi possível salvar as configurações de áudio: {exc}")

    def set_music_volume(self, value):
        self.music_volume = max(0.0, min(1.0, float(value)))
        if self.enabled:
            pygame.mixer.music.set_volume(self.music_volume)

    def set_sfx_volume(self, value):
        self.sfx_volume = max(0.0, min(1.0, float(value)))
        if self.enabled:
            for sound in self.sounds.values():
                sound.set_volume(self.sfx_volume)

    def play(self, name):
        if self.enabled and name in self.sounds:
            self.sounds[name].play()

    def set_wing_active(self, active):
        if not self.enabled or self.wing_channel is None:
            return
        if active and not self.wing_channel.get_busy():
            self.wing_channel.play(self.sounds["wing"], loops=-1)
        elif not active and self.wing_channel.get_busy():
            self.wing_channel.fadeout(100)

    def stop(self):
        if self.enabled:
            pygame.mixer.music.stop()
            pygame.mixer.stop()
            pygame.mixer.quit()
            self.enabled = False
