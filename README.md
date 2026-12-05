# Butterfly Escape — The Last Flight

Jogo 2D desenvolvido em **Python** com **OpenGL 3.3 (Core Profile)** para o Trabalho Final de Computação Gráfica da UFC Russas. O jogador controla uma borboleta em uma arena, enfrenta padrões de disparo do orbe, sobrevive a ondas e acumula pontuação.

**Equipe:** configure `Fadinhas Prili Pi Pi` e `Octávio Galvão - Gabriel Cavalcante` em `src/config.py`.

---

## Sumário

- [Butterfly Escape — The Last Flight](#butterfly-escape--the-last-flight)
  - [Sumário](#sumário)
  - [Requisitos](#requisitos)
  - [Instalação](#instalação)
  - [Execução](#execução)
  - [Controles](#controles)
  - [Organização do projeto](#organização-do-projeto)
    - [Arquivos da raiz](#arquivos-da-raiz)
  - [Descrição dos módulos](#descrição-dos-módulos)
    - [`src/` — código-fonte](#src--código-fonte)
    - [`src/entities/` — entidades do jogo](#srcentities--entidades-do-jogo)
    - [`src/game/` — fluxo e regras da partida](#srcgame--fluxo-e-regras-da-partida)
    - [`src/graphics/` — renderização OpenGL](#srcgraphics--renderização-opengl)
    - [`src/systems/` — sistemas especializados](#srcsystems--sistemas-especializados)
    - [`src/ui/` — interface](#srcui--interface)
  - [Recursos gráficos e sonoros](#recursos-gráficos-e-sonoros)
    - [`assets/audio/`](#assetsaudio)
    - [`assets/shaders/`](#assetsshaders)
    - [`assets/textures/`](#assetstextures)
    - [`assets/textures/effects/`](#assetstextureseffects)
    - [`assets/textures/ui/`](#assetstexturesui)
  - [Conquistas e Relíquias do Voo](#conquistas-e-relíquias-do-voo)
  - [Dados salvos](#dados-salvos)
  - [Documentação e ferramentas auxiliares](#documentação-e-ferramentas-auxiliares)
  - [Requisitos de OpenGL — R17](#requisitos-de-opengl--r17)
  - [Créditos e recursos externos](#créditos-e-recursos-externos)

## Requisitos

- Python 3.10 ou superior (recomendado).
- Driver de vídeo compatível com OpenGL 3.3.
- Dependências Python listadas em `requirements.txt`:
  - `glfw` — criação e gerenciamento da janela e eventos;
  - `PyOpenGL` — acesso às funções OpenGL;
  - `numpy` — operações numéricas e matrizes;
  - `Pillow` — leitura e geração de imagens;
  - `pygame` — reprodução de áudio.

## Instalação

Na raiz do projeto, crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows (PowerShell ou Prompt de Comando):

```powershell
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

As texturas já acompanham o projeto. O script abaixo gera apenas um conjunto básico de texturas placeholder e deve ser usado somente se a pasta `assets/textures/` estiver vazia ou se você quiser recriar esses recursos básicos:

```bash
python tools/generate_textures.py
```

> **Atenção:** a execução do gerador pode sobrescrever alguns arquivos básicos, como `cocoon.png`, `orb.png`, `projectile.png` e `butterfly_sheet.png`. O nome do spritesheet gerado pelo script é `butterfly_sheet.png`, enquanto o recurso distribuído no projeto é `butterfly_morpho_sheet.png`. Portanto, o script não substitui automaticamente todos os recursos gráficos presentes no pacote.

## Execução

Execute a partir da raiz do projeto:

```bash
python src/main.py
```

## Controles

| Tecla | Ação |
|---|---|
| `W`, `A`, `S`, `D` ou setas | Mover a borboleta |
| `ENTER` | Confirmar/iniciar no menu |
| `C` | Abrir a galeria de conquistas no menu |
| `R` | Reiniciar a partida |
| `ESC` | Voltar ao menu ou sair, conforme a tela atual |

---

## Organização do projeto

```text
ButterflyEscape/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── main.py
│   ├── config.py
│   ├── entities/
│   ├── game/
│   ├── graphics/
│   ├── systems/
│   └── ui/
├── assets/
│   ├── audio/
│   ├── fonts/
│   ├── shaders/
│   ├── sprites/
│   └── textures/
│       ├── effects/
│       └── ui/
├── saves/
├── docs/
└── tools/
    └── generate_textures.py
```

### Arquivos da raiz

| Arquivo/pasta | Responsabilidade |
|---|---|
| `README.md` | Documentação, instruções de instalação e execução, controles e visão geral da estrutura. |
| `requirements.txt` | Dependências Python do projeto. |
| `.gitignore` | Define arquivos e diretórios que não devem ser versionados, como caches e configurações locais de áudio. |
| `src/` | Código-fonte da aplicação. |
| `assets/` | Imagens, shaders e arquivos de áudio usados pelo jogo. |
| `saves/` | Dados persistentes do jogador, como conquistas e preferências de áudio. |
| `docs/` | Espaço para documentação complementar e arquitetura. |
| `tools/` | Scripts auxiliares para desenvolvimento e geração de recursos. |

## Descrição dos módulos

### `src/` — código-fonte

| Arquivo/pasta | O que contém |
|---|---|
| `src/main.py` | Ponto de entrada: inicia a aplicação e o jogo. |
| `src/config.py` | Constantes e caminhos globais: janela, arena, diretórios, equipe, velocidade e dimensões da borboleta, parâmetros do orbe, vidas e total de ondas. |
| `src/__init__.py` | Marca `src` como pacote Python. |

### `src/entities/` — entidades do jogo

| Arquivo | O que contém |
|---|---|
| `butterfly.py` | Entidade do jogador: movimento, estado, dano, limites da arena, animação e desenho da borboleta. |
| `cocoon.py` | Entidade do casulo, usada no ciclo de transformação/renascimento. |
| `energy_orb.py` | Orbe adversário e seus padrões de movimento e disparo. |
| `projectile.py` | Criação, atualização e desenho dos projéteis. |
| `__init__.py` | Inicializador do pacote `entities`. |

### `src/game/` — fluxo e regras da partida

| Arquivo | O que contém |
|---|---|
| `game.py` | Classe principal `Game`: inicializa janela e sistemas, coordena o loop, atualiza a partida, desenha as telas e encerra recursos. |
| `game_state.py` | Estados da aplicação/partida e estrutura `MatchStats`, que reúne estatísticas da sessão. |
| `input.py` | Leitura de teclado e mouse e conversão das entradas em movimento do jogador. |
| `wave_manager.py` | Configuração e progressão das ondas, incluindo onda atual e anúncios de mudança. |
| `__init__.py` | Inicializador do pacote `game`. |

### `src/graphics/` — renderização OpenGL

| Arquivo | O que contém |
|---|---|
| `camera.py` | Câmera e ajuste da área visível quando a janela muda de tamanho. |
| `math_utils.py` | Funções matemáticas para projeção ortográfica e matrizes de transformação. |
| `mesh.py` | Malhas geométricas e primitivas, como quadriláteros, círculos e anéis; configuração de buffers. |
| `renderer.py` | Operações de desenho e renderização de formas, incluindo mistura aditiva. |
| `shader.py` | Carregamento, compilação e uso de shaders; envio de uniforms. |
| `text.py` | Renderização de texto e uso de fontes na interface. |
| `texture.py` | Carregamento, ativação e liberação de texturas OpenGL. |
| `__init__.py` | Inicializador do pacote `graphics`. |

### `src/systems/` — sistemas especializados

| Arquivo | O que contém |
|---|---|
| `achievement_system.py` | Cadastro das conquistas, verificação de critérios, desbloqueio, notificações e persistência em JSON. |
| `audio_system.py` | Música, efeitos sonoros, volumes e som contínuo das asas. |
| `collision_system.py` | Detecção e tratamento das colisões entre entidades. |
| `particle_system.py` | Emissão, atualização e desenho de partículas e efeitos visuais. |
| `powerup_system.py` | Módulo reservado à lógica de power-ups. |
| `score_system.py` | Cálculo e atualização da pontuação e de bônus da partida. |
| `sprite_animation.py` | Animação de spritesheets, atualização de quadros e coordenadas UV. |
| `__init__.py` | Inicializador do pacote `systems`. |

### `src/ui/` — interface

| Arquivo | O que contém |
|---|---|
| `hud.py` | Elementos da interface exibidos durante a partida (HUD). |
| `menu.py` | Menu principal, navegação, atualização e seleção de opções. |
| `screens.py` | Telas de vitória, derrota, configurações, créditos e galeria de conquistas; componentes visuais de painéis. |
| `__init__.py` | Inicializador do pacote `ui`. |

---

## Recursos gráficos e sonoros

### `assets/audio/`

| Arquivo | Uso |
|---|---|
| `asas_borboleta.wav` | Som das asas da borboleta. |
| `eclosao.wav` | Efeito de eclosão. |
| `impacto.wav` | Efeito de impacto/colisão. |
| `musica_ambiente.wav` | Música ambiente. |
| `onda_concluida.wav` | Efeito de conclusão de onda. |
| `transformacao_casulo.wav` | Efeito de transformação do casulo. |
| `vitoria.wav` | Efeito de vitória. |

### `assets/shaders/`

| Arquivo | Uso |
|---|---|
| `basic.vert` | Shader de vértice: processa atributos e posições dos vértices. |
| `basic.frag` | Shader de fragmento: define a saída visual dos fragmentos renderizados. |

### `assets/textures/`

| Arquivo | Uso |
|---|---|
| `butterfly_morpho_sheet.png` | Spritesheet usado na animação da borboleta. |
| `cocoon.png` | Textura do casulo. |
| `floating_island.png` | Cenário da ilha flutuante/arena. |
| `galaxy_background.png` | Fundo galáctico. |
| `orb.png` | Textura do orbe. |
| `projectile.png` | Textura dos projéteis. |

### `assets/textures/effects/`

| Arquivo | Uso |
|---|---|
| `butterfly_rebirth.png` | Efeito de renascimento da borboleta. |
| `cocoon_aura.png` | Aura do casulo. |
| `cocoon_break.png` | Efeito de quebra do casulo. |
| `cocoon_transformation.png` | Efeito visual de transformação. |
| `magical_glow.png` | Brilho mágico. |
| `magical_particle.png` | Partícula mágica. |

### `assets/textures/ui/`

| Arquivo | Uso |
|---|---|
| `butterfly_badge.png` | Insígnia visual de borboleta. |
| `ghost_badge.png` | Insígnia visual de fantasma. |
| `button_frame.png` | Moldura de botões. |
| `menu_banner.png` | Banner do menu. |
| `panel_tall.png` | Textura de painel vertical. |
| `panel_wide.png` | Textura de painel horizontal. |

As pastas `assets/fonts/` e `assets/sprites/` são mantidas no repositório por arquivos `.gitkeep`; não há arquivos adicionais nessas pastas nesta versão.

## Conquistas e Relíquias do Voo

A galeria **Relíquias do Voo** reúne 14 conquistas com objetivos variados e progressivos. Os critérios incluem tempo em movimento, distância percorrida, pontuação, ondas alcançadas/concluídas e impactos recebidos.

| Conquista | Objetivo |
|---|---|
| Primeiro Voo | Acumular 10 segundos em movimento. |
| Voo Persistente | Acumular 60 segundos em movimento em uma partida. |
| Asas Intactas | Vencer uma partida sem receber impactos. |
| Sobrevivente | Completar as 10 ondas. |
| Grande Pontuador | Alcançar 5.000 pontos em uma partida. |
| Peregrino do Vazio | Percorrer 1.000 unidades em uma partida. |
| Passos na Névoa | Percorrer 250 unidades em uma partida. |
| Pulso Eterno | Acumular 180 segundos em movimento. |
| Fragmento Estelar | Alcançar 1.000 pontos em uma partida. |
| Além do Crepúsculo | Chegar à onda 5. |
| Última Luz | Chegar à onda 10. |
| Cicatriz de Batalha | Receber 10 impactos em uma partida. |
| Vontade de Casulo | Completar 5 ondas em uma partida. |
| Eco Celestial | Alcançar 10.000 pontos em uma partida. |

Cada conquista possui um sigilo próprio, com referências visuais a asas, mariposas, máscaras, coroas, estrelas, bússolas, cristais, luas, espinhos, casulos e relíquias. A interface diferencia conquistas bloqueadas e desbloqueadas por meio de tratamentos visuais distintos, mantendo a identidade cósmica roxa do jogo.

**Compatibilidade:** os IDs das cinco conquistas originais foram preservados. O progresso é armazenado em JSON e os desbloqueios são salvos imediatamente quando obtidos.

## Dados salvos

| Arquivo | Conteúdo |
|---|---|
| `saves/achievements.json` | Lista dos IDs das conquistas desbloqueadas. |
| `saves/audio_settings.json` | Preferências de volume de música e efeitos sonoros. |
| `saves/.gitkeep` | Mantém a pasta de salvamentos no controle de versão. |

O arquivo `saves/audio_settings.json` pode ser tratado como configuração local do usuário e está listado no `.gitignore` para evitar versionar preferências pessoais de áudio.

## Documentação e ferramentas auxiliares

- `docs/README.md` — arquivo reservado para documentação complementar.
- `docs/ARCHITETURE.md` — arquivo reservado para documentação da arquitetura (o nome está grafado dessa forma no projeto).
- `tools/generate_textures.py` — script Python que gera texturas placeholder básicas usando Pillow. Não recria todos os recursos de efeitos e interface presentes no pacote.

## Requisitos de OpenGL — R17

As marcações `[Rxx]` no código ajudam a localizar a implementação dos requisitos:

| Requisito | Localização principal |
|---|---|
| R01 — Geometria por vértices | `src/graphics/mesh.py` (`create_quad`, `create_circle`, `create_ring`) |
| R02 — VBO / VAO (e EBO) | `src/graphics/mesh.py` (`Mesh.__init__`) |
| R03 — Shaders | `assets/shaders/basic.vert`, `assets/shaders/basic.frag` e `src/graphics/shader.py` |
| R04 — Transformações | `src/graphics/math_utils.py` (`model_matrix`), `src/graphics/renderer.py` e `src/entities/butterfly.py` |
| R05 — Projeção ortográfica | `src/graphics/math_utils.py` (`ortho`) e `src/graphics/camera.py` |
| R06 — Texturas | `src/graphics/texture.py` e `assets/textures/` |
| R07 — Animação | `src/entities/butterfly.py` (spritesheet das asas) e `src/entities/energy_orb.py` (pulso) |
| R09 — Teclado | `src/game/input.py` |
| R11 — Colisões | `src/systems/collision_system.py` |
| Desafio extra — Partículas | `src/systems/particle_system.py` |

## Créditos e recursos externos

As texturas básicas geradas pelo script `tools/generate_textures.py` são recursos procedurais do próprio projeto. Para qualquer recurso externo que venha a ser adicionado, registre aqui a fonte, autoria e licença correspondente. Os arquivos de áudio e demais imagens distribuídos no pacote devem ter seus créditos/licenças documentados pela equipe caso sejam provenientes de terceiros.
