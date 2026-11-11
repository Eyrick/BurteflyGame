"""Texto via Pillow -> textura (cache). Coordenadas em unidades de mundo (= pixels)."""
from PIL import Image, ImageDraw, ImageFont
from src.graphics.texture import Texture

_FONT_CANDIDATES = ["DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "Arial.ttf"]


def _load_font(size):
    for name in _FONT_CANDIDATES:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size)
    except TypeError:
        return ImageFont.load_default()


class TextRenderer:
    def __init__(self, renderer):
        self.renderer = renderer
        self._cache = {}

    def _get(self, text, size):
        key = (text, size)
        if key not in self._cache:
            if len(self._cache) > 200:       # evita vazamento (HUD muda a cada frame)
                for t in self._cache.values():
                    t.delete()
                self._cache.clear()
            font = _load_font(size)
            l, t, r, b = font.getbbox(text)
            img = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
            ImageDraw.Draw(img).text((4 - l, 4 - t), text, font=font, fill=(255, 255, 255, 255))
            self._cache[key] = Texture(img)
        return self._cache[key]

    def draw(self, text, x, y, size=24, color=(1, 1, 1, 1), align="center"):
        tex = self._get(text, size)
        if align == "left":
            x += tex.width / 2
        elif align == "right":
            x -= tex.width / 2
        self.renderer.draw_quad(x, y, tex.width, tex.height, color=color, texture=tex)
