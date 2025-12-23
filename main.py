import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
VERSION = pygame.version.ver


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    time = pygame.time.Clock()
    dt = 0
    y = SCREEN_HEIGHT / 2  # Delete later
    x = SCREEN_WIDTH / 2  # Delete late

    #  Creating Group objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    #  <Class>.<containers> = <groups>
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Player.containers = (updatable, drawable)

    # instantiating objects
    player = Player(x, y, PLAYER_RADIUS)
    asteroidfield = AsteroidField()

    #  Main Game Loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for updatables in updatable:
            updatables.update(dt)
        for drawables in drawable:
            drawables.draw(screen)

        pygame.display.flip()
        delta_time = time.tick(60)
        dt = delta_time / 1000


if __name__ == "__main__":
    main()
