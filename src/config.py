"""Constantes globais do jogo."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SHADERS_DIR = ASSETS / "shaders"
TEXTURES_DIR = ASSETS / "textures"
SAVES_DIR = ROOT / "saves"

WINDOW_WIDTH = 900
WINDOW_HEIGHT = 900
WINDOW_TITLE = "Butterfly Escape - The Last Flight"
WORLD_HALF_W = WINDOW_WIDTH / 2
WORLD_HALF_H = WINDOW_HEIGHT / 2

# Limites elípticos alinhados à superfície superior da nova ilha.
# A imagem é renderizada na proporção original (1369:1013); a elipse
# acompanha o piso superior, sem incluir a parte inferior das rochas.
# O centro do jogo acompanha o centro visual do piso (acima do centro da textura).
ARENA_CENTER_X = 0.0
ARENA_CENTER_Y = 53.0
# Limites ajustados ao contorno da superfície superior, sem incluir as rochas inferiores.
ARENA_RADIUS_X = 530.0
ARENA_RADIUS_Y = 245.0
BUTTERFLY_ARENA_RADIUS_X = 500.0
BUTTERFLY_ARENA_RADIUS_Y = 215.0

TEAM_NAME = "fadinhas prili pi pi"
TEAM_MEMBERS = ["Octávio Eyrick", "Gabriel Cavalcante"]

BUTTERFLY_SPEED = 260.0
BUTTERFLY_DRAW_SIZE = 64.0
BUTTERFLY_HITBOX_RADIUS = 10.0
WING_FPS = 12.0

ORB_RADIUS = 36.0
INITIAL_LIVES = 3
TOTAL_WAVES = 10
