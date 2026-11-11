#version 330 core
// [R03] Fragment shader: cor sólida ou textura multiplicada por uma cor (tint).
in vec2 vUV;
out vec4 FragColor;

uniform sampler2D uTexture;   // [R06]
uniform bool uUseTexture;
uniform vec4 uColor;

void main() {
    vec4 c = uColor;
    if (uUseTexture) c *= texture(uTexture, vUV);
    if (c.a < 0.01) discard;
    FragColor = c;
}
