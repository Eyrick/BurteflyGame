
class SpriteAnimation:
    def __init__(self, texture, frame_count, duration, loop=False):
        self.texture = texture
        self.frame_count = frame_count
        self.duration = duration
        self.loop = loop

        self.timer = 0.0
        self.finished = False

        self.frame_duration = duration / frame_count

    def update(self, dt):
        if self.finished:
            return

        self.timer += dt

        if self.timer >= self.duration:
            if self.loop:
                self.timer %= self.duration
            else:
                self.timer = self.duration
                self.finished = True

    @property
    def frame(self):
        index = int(self.timer / self.frame_duration)

        return min(index, self.frame_count - 1)

    @property
    def uv_rect(self):
        frame_width = 1.0 / self.frame_count

        return (
            self.frame * frame_width,
            0.0,
            frame_width,
            1.0
        )

    def draw(self, renderer, x, y, width, height):
        renderer.draw_quad(
            x, y,
            width, height,
            texture=self.texture,
            uv_rect=self.uv_rect
        )
