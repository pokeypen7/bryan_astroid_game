from circleshape import CircleShape, pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.position = pygame.Vector2(x, y)

    def draw(self, screen):

        color = "white"
        pygame.draw.circle(screen,
                           color,
                           self.position,
                           self.radius,
                           LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        old_radius = self.radius
        split_angle = random.uniform(20, 50)
        v1 = self.velocity.rotate(split_angle)
        v2 = self.velocity.rotate(-split_angle)
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position[0], self.position[1], new_radius)
        a2 = Asteroid(self.position[0], self.position[1], new_radius)
        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2


