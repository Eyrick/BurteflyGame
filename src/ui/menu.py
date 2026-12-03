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

    def __init__(self, text):
        self.text = text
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
        # Painel escuro e moldura dourada: base visual para a identidade da referência.
        renderer.draw_quad(0, -35, 510, 510, color=(0.025, 0.025, 0.075, 0.90))
        renderer.draw_ring(0, -35, 252, color=(0.43, 0.36, 0.62, 0.95))
        renderer.draw_ring(0, -35, 245, color=(0.78, 0.66, 0.47, 0.75))
        self.text.draw("BUTTERFLY ESCAPE", 0, 265, 48,
                       color=(0.91, 0.85, 1.0, 1))
        self.text.draw("THE LAST FLIGHT", 0, 222, 20,
                       color=(0.73, 0.67, 0.91, 1))
        self.text.draw("Selecione uma opção", 0, 165, 17,
                       color=(0.70, 0.68, 0.79, 1))

        for index, ((label, _action), y) in enumerate(zip(self.ITEMS, self.ITEM_Y)):
            selected = index == self.selected_index
            if selected:
                renderer.draw_quad(0, y, 430, 48,
                                   color=(0.31, 0.22, 0.43, 0.95))
                renderer.draw_ring(0, y, 22, color=(0.92, 0.76, 0.52, 1))
                self.text.draw(">", -190, y - 8, 20,
                               color=(1.0, 0.83, 0.59, 1))
            self.text.draw(label, 0, y - 8, 23,
                           color=(1.0, 0.86, 0.65, 1) if selected
                           else (0.82, 0.81, 0.90, 1))

        self.text.draw("↑  ↓  Navegar     ENTER  Selecionar     Mouse  Clicar",
                       0, -260, 14, color=(0.65, 0.65, 0.76, 1))
        self.text.draw(config.TEAM_NAME, 0, -305, 19,
                       color=(0.88, 0.78, 0.95, 1))
        self.text.draw(" | ".join(config.TEAM_MEMBERS), 0, -330, 14,
                       color=(0.72, 0.72, 0.8, 1))
