"""[R01][R02] Geometria a partir de vértices + VAO/VBO(/EBO)."""
import ctypes
import numpy as np
from OpenGL.GL import (
    glGenVertexArrays, glBindVertexArray, glGenBuffers, glBindBuffer, glBufferData,
    glEnableVertexAttribArray, glVertexAttribPointer, glDrawArrays, glDrawElements,
    glDeleteVertexArrays, glDeleteBuffers, GL_ARRAY_BUFFER, GL_ELEMENT_ARRAY_BUFFER,
    GL_STATIC_DRAW, GL_FLOAT, GL_FALSE, GL_TRIANGLES, GL_TRIANGLE_FAN, GL_TRIANGLE_STRIP,
    GL_UNSIGNED_INT,
)

FLOATS_PER_VERTEX = 4  # x, y, u, v


class Mesh:
    """Layout do vértice: location 0 = posição (vec2), location 1 = UV (vec2)."""

    def __init__(self, vertices, mode=GL_TRIANGLES, indices=None):
        vertices = np.asarray(vertices, dtype=np.float32)
        self.mode = mode
        self.count = len(vertices) // FLOATS_PER_VERTEX
        self.ebo = None

        self.vao = glGenVertexArrays(1)           # [R02] VAO
        glBindVertexArray(self.vao)

        self.vbo = glGenBuffers(1)                # [R02] VBO
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

        stride = FLOATS_PER_VERTEX * 4
        glEnableVertexAttribArray(0)
        glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(0))
        glEnableVertexAttribArray(1)
        glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(8))

        self.index_count = 0
        if indices is not None:
            indices = np.asarray(indices, dtype=np.uint32)
            self.index_count = len(indices)
            self.ebo = glGenBuffers(1)
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, self.ebo)
            glBufferData(GL_ELEMENT_ARRAY_BUFFER, indices.nbytes, indices, GL_STATIC_DRAW)

        glBindVertexArray(0)

    def draw(self):
        glBindVertexArray(self.vao)
        if self.ebo is not None:
            glDrawElements(self.mode, self.index_count, GL_UNSIGNED_INT, None)
        else:
            glDrawArrays(self.mode, 0, self.count)
        glBindVertexArray(0)

    def destroy(self):
        glDeleteVertexArrays(1, [self.vao])
        glDeleteBuffers(1, [self.vbo])
        if self.ebo is not None:
            glDeleteBuffers(1, [self.ebo])


def create_quad():
    """Quadrado unitário centrado na origem (-0.5..0.5), com UV 0..1. Usa EBO."""
    v = [-0.5, -0.5, 0, 0,
          0.5, -0.5, 1, 0,
          0.5,  0.5, 1, 1,
         -0.5,  0.5, 0, 1]
    return Mesh(v, GL_TRIANGLES, indices=[0, 1, 2, 2, 3, 0])


def create_circle(segments=64):
    """Disco de raio 1 (TRIANGLE_FAN). UV mapeada para o quadrado que o circunscreve."""
    v = [0, 0, 0.5, 0.5]
    for i in range(segments + 1):
        a = 2 * np.pi * i / segments
        x, y = np.cos(a), np.sin(a)
        v += [x, y, 0.5 + 0.5 * x, 0.5 + 0.5 * y]
    return Mesh(v, GL_TRIANGLE_FAN)


def create_ring(inner=0.985, segments=96):
    """Anel de raio externo 1 e interno `inner` (TRIANGLE_STRIP) - usado na borda da arena."""
    v = []
    for i in range(segments + 1):
        a = 2 * np.pi * i / segments
        x, y = np.cos(a), np.sin(a)
        v += [x, y, 0.5 + 0.5 * x, 0.5 + 0.5 * y]
        v += [x * inner, y * inner, 0.5 + 0.5 * x * inner, 0.5 + 0.5 * y * inner]
    return Mesh(v, GL_TRIANGLE_STRIP)
