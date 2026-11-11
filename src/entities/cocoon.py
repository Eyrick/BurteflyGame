"""Casulo (Etapa 5): estado da borboleta após levar dano."""


class Cocoon:
    CLOSED_TIME = 2.0   # fechado e invulnerável
    HATCH_TIME = 1.0    # animação de eclosão (ainda invulnerável)

    # TODO (Etapa 5): timer, fases (fechado/eclosão), desenhar textura cocoon.png,
    # emitir partículas na eclosão. Pode virar um estado dentro de Butterfly.
