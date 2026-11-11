"""[R05] Câmera 2D com projeção ortográfica (centro do mundo = centro da tela)."""
from src.graphics.math_utils import ortho


class Camera:
    def __init__(self, half_w, half_h):
        self.half_w, self.half_h = half_w, half_h
        # TODO (opcional): posição da câmera para o desafio "câmera 2D móvel".

    @property
    def projection(self):
        return ortho(-self.half_w, self.half_w, -self.half_h, self.half_h)
