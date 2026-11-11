"""Matrizes 4x4 (numpy, row-major). Enviadas ao shader com transpose=GL_TRUE."""
import numpy as np


def ortho(left, right, bottom, top, near=-1.0, far=1.0):
    """[R05] Matriz de projeção ortográfica."""
    return np.array([
        [2 / (right - left), 0, 0, -(right + left) / (right - left)],
        [0, 2 / (top - bottom), 0, -(top + bottom) / (top - bottom)],
        [0, 0, -2 / (far - near), -(far + near) / (far - near)],
        [0, 0, 0, 1],
    ], dtype=np.float32)


def translate(x, y):
    m = np.identity(4, dtype=np.float32)
    m[0, 3], m[1, 3] = x, y
    return m


def rotate_z(angle):
    c, s = np.cos(angle), np.sin(angle)
    m = np.identity(4, dtype=np.float32)
    m[0, 0], m[0, 1], m[1, 0], m[1, 1] = c, -s, s, c
    return m


def scale(sx, sy):
    m = np.identity(4, dtype=np.float32)
    m[0, 0], m[1, 1] = sx, sy
    return m


def model_matrix(x, y, angle=0.0, sx=1.0, sy=1.0):
    """[R04] Model = T * R * S (a escala é aplicada primeiro, depois rotação e translação)."""
    return translate(x, y) @ rotate_z(angle) @ scale(sx, sy)
