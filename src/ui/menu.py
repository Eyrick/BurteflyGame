"""Menu principal navegável por mouse e teclado."""
import glfw
from src import config


class Menu:
    ITEMS = (
        ("Jogar Solo", "solo"),
        ("Cooperativo", "coop"),
        ("Configurações", "settings"),
        ("Conquistas", "achievements"),
        ("Créditos", "credits"),
        ("Sair", "quit"),
    )
    ITEM_Y = (105, 45, -15, -75, -135, -195)
    HALF_WIDTH = 205
    HALF_HEIGHT = 23

    def __init__(self, text, banner_texture=None, panel_texture=None, button_texture=None):
        self.text = text
        self.banner_texture = banner_texture
        self.panel_texture = panel_texture
        self.button_texture = button_texture
        self.selected_index = 0
        self.hover_index = None

    def update(self, input_state, mouse_world=None):
        """Retorna uma ação quando o jogador confirma uma opção."""
        if input_state.pressed(glfw.KEY_UP):  # GLFW_KEY_UP
            self.selected_index = (self.selected_index - 1) % len(self.ITEMS)
        elif input_state.pressed(glfw.KEY_DOWN):  # GLFW_KEY_DOWN
            self.selected_index = (self.selected_index + 1) % len(self.ITEMS)

        self.hover_index = None
        if mouse_world is not None:
            mx, my = mouse_world
            for index, center_y in enumerate(self.ITEM_Y):
                if (abs(mx) <= self.HALF_WIDTH and
                        abs(my - center_y) <= self.HALF_HEIGHT):
                    self.hover_index = index
                    self.selected_index = index
                    break

        if input_state.mouse_pressed() and self.hover_index is not None:
            return self.ITEMS[self.selected_index][1]
        if input_state.pressed(glfw.KEY_ENTER):  # GLFW_KEY_ENTER
            return self.ITEMS[self.selected_index][1]
        return None

    def draw(self):
        renderer = self.text.renderer
        # Painel e moldura cósmica: arte sem texto para manter os controles dinâmicos.
        if self.panel_texture:
            renderer.draw_quad(0, -30, 540, 620, texture=self.panel_texture)
        else:
            renderer.draw_quad(0, -35, 510, 510, color=(0.025, 0.025, 0.075, 0.90))
        if self.banner_texture:
            renderer.draw_quad(0, 250, 650, 225, texture=self.banner_texture)
        self.text.draw("BUTTERFLY ESCAPE", 0, 265, 48,
                       color=(0.96, 0.90, 1.0, 1))
        self.text.draw("THE LAST FLIGHT", 0, 222, 20,
                       color=(0.83, 0.75, 1.0, 1))
        self.text.draw("Selecione uma opção", 0, 165, 17,
                       color=(0.82, 0.76, 0.95, 1))

        for index, ((label, _action), y) in enumerate(zip(self.ITEMS, self.ITEM_Y)):
            selected = index == self.selected_index
            if selected:
                # Destaque simples: evita comprimir a moldura ornamental
                # do botão, cuja proporção original fazia a linha atravessar
                # visualmente o texto da opção selecionada.
                renderer.draw_quad(0, y, 430, 44,
                                   color=(0.12, 0.075, 0.24, 0.96))
                renderer.draw_quad(0, y + 23, 390, 1.5,
                                   color=(0.82, 0.66, 1.0, 0.95))
                renderer.draw_quad(0, y - 23, 390, 1.5,
                                   color=(0.82, 0.66, 1.0, 0.95))
                renderer.draw_quad(-218, y, 5, 5,
                                   color=(1.0, 0.84, 0.62, 1))
                renderer.draw_quad(218, y, 5, 5,
                                   color=(1.0, 0.84, 0.62, 1))
            self.text.draw(label, 0, y - 8, 23,
                           color=(1.0, 0.91, 0.76, 1) if selected
                           else (0.88, 0.84, 0.98, 1))

        self.text.draw("↑  ↓  Navegar     ENTER  Selecionar     Mouse  Clicar",
                       0, -260, 14, color=(0.78, 0.74, 0.88, 1))
        self.text.draw(config.TEAM_NAME, 0, -305, 19,
                       color=(0.94, 0.84, 1.0, 1))
        self.text.draw(" | ".join(config.TEAM_MEMBERS), 0, -330, 14,
                       color=(0.82, 0.78, 0.91, 1))
