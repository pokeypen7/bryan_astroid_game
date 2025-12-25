from circleshape import CircleShape, pygame
from constants import LINE_WIDTH, SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius=SHOT_RADIUS)
        self.position = pygame.Vector2(x, y)


    def draw(self, screen):

        color = "white"
        pygame.draw.circle(screen, color, self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
