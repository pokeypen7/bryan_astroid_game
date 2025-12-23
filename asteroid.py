from circleshape import CircleShape, pygame
from constants import LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self,
             screen: object,
             position: tuple,  # ?
             radius: int,
             width=LINE_WIDTH,
             color="white"
             ):
        position = pygame.Vector2(self.x, self.y)
        pygame.draw.circle(screen, position,
                           radius, width, color)

    def update(self, dt):
        self.x += super().velocity * dt
        self.y += super().velocity * dt
