"""Constantes globais do jogo."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SHADERS_DIR = ASSETS / "shaders"
TEXTURES_DIR = ASSETS / "textures"
SAVES_DIR = ROOT / "saves"

# Janela / mundo: 1 unidade de mundo = 1 pixel, origem no centro da tela.
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 900
WINDOW_TITLE = "Butterfly Escape - The Last Flight"
WORLD_HALF_W = WINDOW_WIDTH / 2
WORLD_HALF_H = WINDOW_HEIGHT / 2

ARENA_RADIUS = 380.0

TEAM_NAME = "Nome da Equipe"
TEAM_MEMBERS = ["Integrante 1", "Integrante 2", "Integrante 3"]

# Borboleta
BUTTERFLY_SPEED = 260.0       # unidades/s
BUTTERFLY_DRAW_SIZE = 64.0
BUTTERFLY_HITBOX_RADIUS = 10.0
WING_FPS = 12.0

# Esfera de energia
ORB_RADIUS = 36.0

# Jogo
INITIAL_LIVES = 3
TOTAL_WAVES = 10
