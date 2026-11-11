"""Ponto de entrada: python src/main.py  (ou python -m src.main)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.game.game import Game  # noqa: E402


def main():
    Game().run()


if __name__ == "__main__":
    main()
