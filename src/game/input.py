"""[R09] Entrada de teclado (GLFW) com detecção de "pressionou agora"."""
import math
import glfw

TRACKED = [
    glfw.KEY_W, glfw.KEY_A, glfw.KEY_S, glfw.KEY_D,
    glfw.KEY_UP, glfw.KEY_DOWN, glfw.KEY_LEFT, glfw.KEY_RIGHT,
    glfw.KEY_ENTER, glfw.KEY_ESCAPE, glfw.KEY_R, glfw.KEY_C,
]


class Input:
    def __init__(self, window):
        self.window = window
        self._curr, self._prev = set(), set()

    def update(self):
        self._prev = self._curr
        self._curr = {k for k in TRACKED if glfw.get_key(self.window, k) == glfw.PRESS}

    def down(self, key):
        return key in self._curr

    def pressed(self, key):
        return key in self._curr and key not in self._prev

    def move_axis(self):
        """Eixo de movimento normalizado: diagonais não são mais rápidas."""
        x = int(self.down(glfw.KEY_D) or self.down(glfw.KEY_RIGHT)) - \
            int(self.down(glfw.KEY_A) or self.down(glfw.KEY_LEFT))
        y = int(self.down(glfw.KEY_W) or self.down(glfw.KEY_UP)) - \
            int(self.down(glfw.KEY_S) or self.down(glfw.KEY_DOWN))
        length = math.hypot(x, y)
        return (x / length, y / length) if length else (0.0, 0.0)
