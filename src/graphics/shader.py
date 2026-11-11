"""[R03] Compilação e uso de shaders GLSL."""
from OpenGL.GL import (
    glCreateShader, glShaderSource, glCompileShader, glGetShaderiv, glGetShaderInfoLog,
    glCreateProgram, glAttachShader, glLinkProgram, glGetProgramiv, glGetProgramInfoLog,
    glDeleteShader, glUseProgram, glGetUniformLocation, glUniformMatrix4fv, glUniform4f,
    glUniform1i, GL_VERTEX_SHADER, GL_FRAGMENT_SHADER, GL_COMPILE_STATUS, GL_LINK_STATUS,
    GL_TRUE,
)


class Shader:
    def __init__(self, vert_path, frag_path):
        vs = self._compile(vert_path.read_text(encoding="utf-8"), GL_VERTEX_SHADER)
        fs = self._compile(frag_path.read_text(encoding="utf-8"), GL_FRAGMENT_SHADER)
        self.program = glCreateProgram()
        glAttachShader(self.program, vs)
        glAttachShader(self.program, fs)
        glLinkProgram(self.program)
        if not glGetProgramiv(self.program, GL_LINK_STATUS):
            raise RuntimeError(glGetProgramInfoLog(self.program).decode())
        glDeleteShader(vs)
        glDeleteShader(fs)
        self._locations = {}

    @staticmethod
    def _compile(source, kind):
        sh = glCreateShader(kind)
        glShaderSource(sh, source)
        glCompileShader(sh)
        if not glGetShaderiv(sh, GL_COMPILE_STATUS):
            raise RuntimeError(glGetShaderInfoLog(sh).decode())
        return sh

    def use(self):
        glUseProgram(self.program)

    def _loc(self, name):
        if name not in self._locations:
            self._locations[name] = glGetUniformLocation(self.program, name)
        return self._locations[name]

    def set_mat4(self, name, matrix):
        glUniformMatrix4fv(self._loc(name), 1, GL_TRUE, matrix)

    def set_vec4(self, name, v):
        glUniform4f(self._loc(name), *v)

    def set_int(self, name, value):
        glUniform1i(self._loc(name), int(value))
