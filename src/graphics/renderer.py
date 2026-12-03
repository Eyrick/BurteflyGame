
"""Renderer OpenGL com câmera adaptável à resolução da janela."""
from OpenGL.GL import (
    glClearColor, glClear, glEnable, glBlendFunc, glViewport,
    GL_COLOR_BUFFER_BIT, GL_BLEND, GL_SRC_ALPHA,
    GL_ONE_MINUS_SRC_ALPHA, GL_ONE,
)

from src import config
from src.graphics.shader import Shader
from src.graphics.camera import Camera
from src.graphics.mesh import create_quad, create_circle, create_ring
from src.graphics.math_utils import model_matrix


class Renderer:
    def __init__(self):
        self.shader = Shader(
            config.SHADERS_DIR / "basic.vert",
            config.SHADERS_DIR / "basic.frag"
        )

        self.camera = Camera(
            config.WORLD_HALF_W,
            config.WORLD_HALF_H
        )

        self.quad = create_quad()
        self.circle = create_circle()
        self.ring = create_ring()

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    def begin_frame(
        self,
        fb_width,
        fb_height,
        clear=(0.04, 0.03, 0.08, 1.0)
    ):
        if fb_width <= 0 or fb_height <= 0:
            return

        # Atualiza a câmera conforme a resolução atual.
        self.camera.resize(fb_width, fb_height)

        glViewport(0, 0, fb_width, fb_height)

        glClearColor(*clear)
        glClear(GL_COLOR_BUFFER_BIT)

        self.shader.use()

        self.shader.set_mat4(
            "uProjection",
            self.camera.projection
        )

    def set_additive(self, enabled):
        """Mistura aditiva para brilho e partículas."""
        glBlendFunc(
            GL_SRC_ALPHA,
            GL_ONE if enabled else GL_ONE_MINUS_SRC_ALPHA
        )

    def draw(
        self,
        mesh,
        x,
        y,
        sx=1.0,
        sy=1.0,
        angle=0.0,
        color=(1, 1, 1, 1),
        texture=None,
        uv_rect=(0, 0, 1, 1)
    ):
        self.shader.set_mat4(
            "uModel",
            model_matrix(x, y, angle, sx, sy)
        )

        self.shader.set_vec4("uColor", color)
        self.shader.set_vec4("uUvRect", uv_rect)

        if texture is not None:
            texture.bind(0)
            self.shader.set_int("uTexture", 0)
            self.shader.set_int("uUseTexture", 1)
        else:
            self.shader.set_int("uUseTexture", 0)

        mesh.draw()

    def draw_quad(self, x, y, w, h, **kw):
        self.draw(self.quad, x, y, w, h, **kw)

    def draw_circle(self, x, y, radius, **kw):
        self.draw(self.circle, x, y, radius, radius, **kw)

    def draw_ring(self, x, y, radius, **kw):
        self.draw(self.ring, x, y, radius, radius, **kw)
