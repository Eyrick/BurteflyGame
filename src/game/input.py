"""Entrada de teclado GLFW para os dois jogadores."""
import math
import glfw

TRACKED = [
    glfw.KEY_W, glfw.KEY_A, glfw.KEY_S, glfw.KEY_D,
    glfw.KEY_UP, glfw.KEY_DOWN, glfw.KEY_LEFT, glfw.KEY_RIGHT,
    glfw.KEY_ENTER, glfw.KEY_ESCAPE, glfw.KEY_R, glfw.KEY_C,
    glfw.KEY_2, glfw.KEY_F11, glfw.KEY_F5,
]


class Input:
    def __init__(self, window):
        self.window = window
        self._curr, self._prev = set(), set()
        self._mouse_down = False
        self._mouse_prev = False

    def update(self):
        self._prev = self._curr
        self._mouse_prev = self._mouse_down
        self._mouse_down = glfw.get_mouse_button(self.window, glfw.MOUSE_BUTTON_LEFT) == glfw.PRESS
        self._curr = {
            key for key in TRACKED
            if glfw.get_key(self.window, key) == glfw.PRESS
        }

    def mouse_pressed(self):
        return self._mouse_down and not self._mouse_prev

    def mouse_down(self):
        """Indica se o botão esquerdo do mouse está pressionado."""
        return self._mouse_down

    def down(self, key):
        return key in self._curr

    def pressed(self, key):
        return key in self._curr and key not in self._prev

    def _axis(self, left, right, down, up):
        x = int(self.down(right)) - int(self.down(left))
        y = int(self.down(up)) - int(self.down(down))
        length = math.hypot(x, y)
        return (x / length, y / length) if length else (0.0, 0.0)

    def move_axis_p1(self):
        """Jogador 1: WASD."""
        return self._axis(glfw.KEY_A, glfw.KEY_D, glfw.KEY_S, glfw.KEY_W)

    def move_axis_p2(self):
        """Jogador 2: setas direcionais."""
        return self._axis(
            glfw.KEY_LEFT, glfw.KEY_RIGHT, glfw.KEY_DOWN, glfw.KEY_UP
        )

    def move_axis(self):
        """Compatibilidade com chamadas antigas: WASD."""
        return self.move_axis_p1()
