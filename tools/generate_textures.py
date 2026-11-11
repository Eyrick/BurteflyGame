"""Gera texturas placeholder em assets/textures (substitua por arte própria quando quiser).

Uso: python tools/generate_textures.py
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "assets" / "textures"
OUT.mkdir(parents=True, exist_ok=True)


def butterfly_sheet(frames=4, size=64):
    """Spritesheet horizontal: asas abertas -> fechando (frame 0..3)."""
    sheet = Image.new("RGBA", (size * frames, size), (0, 0, 0, 0))
    openness = [1.0, 0.75, 0.45, 0.2]
    for i in range(frames):
        im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        c, k = size / 2, openness[i]
        for side in (-1, 1):
            w = 26 * k
            d.ellipse([c + side * 3 + (0 if side > 0 else -w), c - 24,
                       c + side * 3 + (w if side > 0 else 0), c - 2], fill=(255, 140, 40, 255),
                      outline=(90, 30, 10, 255), width=2)
            d.ellipse([c + side * 3 + (0 if side > 0 else -w * 0.8), c - 2,
                       c + side * 3 + (w * 0.8 if side > 0 else 0), c + 20],
                      fill=(255, 200, 70, 255), outline=(90, 30, 10, 255), width=2)
        d.ellipse([c - 3, c - 18, c + 3, c + 22], fill=(40, 20, 20, 255))
        sheet.paste(im, (i * size, 0))
    sheet.save(OUT / "butterfly_sheet.png")


def glow(name, color, size=128):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = im.load()
    c = size / 2
    for y in range(size):
        for x in range(size):
            r = math.hypot(x - c, y - c) / c
            if r < 1:
                a = int(255 * (1 - r) ** 1.5)
                core = max(0.0, 1 - r * 2.2)
                px[x, y] = tuple(int(v + (255 - v) * core) for v in color) + (a,)
    im.save(OUT / name)


def cocoon(size=64):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([20, 6, 44, 58], fill=(230, 225, 210, 255), outline=(120, 110, 90, 255), width=2)
    for y in range(14, 54, 8):
        d.line([22, y, 42, y + 4], fill=(170, 160, 140, 255), width=2)
    im.save(OUT / "cocoon.png")


if __name__ == "__main__":
    butterfly_sheet()
    glow("orb.png", (120, 80, 255))
    glow("projectile.png", (255, 255, 255), 64)   # branca: tingida pelo uColor no shader
    cocoon()
    print("Texturas geradas em", OUT)
