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

ARENA_RADIUS = 380.0

TEAM_NAME = "fadinhas prili pi pi"
TEAM_MEMBERS = ["Octávio Eyrick", "Gabriel Cavalcante"]

BUTTERFLY_SPEED = 260.0
BUTTERFLY_DRAW_SIZE = 64.0
BUTTERFLY_HITBOX_RADIUS = 10.0
WING_FPS = 12.0

ORB_RADIUS = 36.0
INITIAL_LIVES = 3
TOTAL_WAVES = 10
