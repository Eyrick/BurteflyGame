#version 330 core
// [R03] Vertex shader: aplica modelo (transformações) e projeção ortográfica.
layout(location = 0) in vec2 aPos;
layout(location = 1) in vec2 aUV;

uniform mat4 uProjection;   // [R05] projeção ortográfica
uniform mat4 uModel;        // [R04] translação * rotação * escala
uniform vec4 uUvRect;       // (offset_x, offset_y, scale_x, scale_y) -> recorte de spritesheet

out vec2 vUV;

void main() {
    vUV = uUvRect.xy + aUV * uUvRect.zw;
    gl_Position = uProjection * uModel * vec4(aPos, 0.0, 1.0);
}
