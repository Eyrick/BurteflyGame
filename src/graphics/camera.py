
"""Câmera 2D com projeção ortográfica adaptável à resolução."""
from src.graphics.math_utils import ortho


class Camera:
    def __init__(self, half_w, half_h):
        self.base_half_w = float(half_w)
        self.base_half_h = float(half_h)

        self.half_w = self.base_half_w
        self.half_h = self.base_half_h

    def resize(self, framebuffer_width, framebuffer_height):
        """Ajusta a área visível sem distorcer os elementos do jogo."""

        if framebuffer_width <= 0 or framebuffer_height <= 0:
            return

        aspect = framebuffer_width / framebuffer_height

        if aspect >= 1.0:
            # Tela horizontal: amplia a visão horizontal.
            self.half_h = self.base_half_h
            self.half_w = self.base_half_h * aspect
        else:
            # Tela vertical: amplia a visão vertical.
            self.half_w = self.base_half_w
            self.half_h = self.base_half_w / aspect

    @property
    def projection(self):
        return ortho(
            -self.half_w,
            self.half_w,
            -self.half_h,
            self.half_h
        )
