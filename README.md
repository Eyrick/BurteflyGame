# Butterfly Escape — The Last Flight

Jogo 2D em Python + OpenGL 3.3 (core) para o Trabalho Final de Computação Gráfica (UFC Russas).

**Equipe:** edite `TEAM_NAME` e `TEAM_MEMBERS` em `src/config.py`.

## Instalação
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python tools/generate_textures.py   # só se assets/textures estiver vazio
```

## Execução
```bash
python src/main.py
```

## Controles
| Tecla | Ação |
|---|---|
| WASD / Setas | Mover a borboleta |
| ENTER | Iniciar (menu) |
| C | Conquistas (menu) |
| R | Reiniciar partida |
| ESC | Voltar ao menu / sair |

## Onde está cada recurso de OpenGL (R17)
Procure no código as marcas `[Rxx]`:

| Requisito | Local |
|---|---|
| R01 Geometria por vértices | `src/graphics/mesh.py` (`create_quad`, `create_circle`, `create_ring`) |
| R02 VBO / VAO (e EBO) | `src/graphics/mesh.py` (`Mesh.__init__`) |
| R03 Shaders | `assets/shaders/basic.vert`, `basic.frag`, `src/graphics/shader.py` |
| R04 Transformações | `src/graphics/math_utils.py` (`model_matrix`), `src/graphics/renderer.py`, `src/entities/butterfly.py` |
| R05 Projeção ortográfica | `src/graphics/math_utils.py` (`ortho`), `src/graphics/camera.py` |
| R06 Texturas | `src/graphics/texture.py`, `assets/textures/` |
| R07 Animação | `butterfly.py` (spritesheet das asas), `energy_orb.py` (pulso) |
| R09 Teclado | `src/game/input.py` |
| R11 Colisões | `src/systems/collision_system.py` |
| Desafio extra | Sistema de partículas: `src/systems/particle_system.py` |

## Estrutura
Ver `src/` — `game/` (loop, estados, ondas), `entities/`, `systems/`, `graphics/`, `ui/`.

## Créditos de recursos externos
As texturas atuais são geradas por `tools/generate_textures.py` (autoria própria). Liste aqui fontes/licenças de qualquer recurso externo.

## Conquistas e relíquias

A galeria **Relíquias do Voo** reúne 14 conquistas com objetivos progressivos
de tempo em movimento, distância percorrida, pontuação, ondas concluídas e
resistência a impactos. Cada conquista possui um sigilo geométrico próprio;
relíquias seladas aparecem em tons apagados e as despertas recebem realce
dourado/roxo. Os IDs antigos e o formato JSON de `saves/achievements.json`
foram preservados para manter os desbloqueios existentes.
