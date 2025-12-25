from shot import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import *
from constants import PLAYER_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import *
import pygame
import sys
VERSION = pygame.version.ver


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    time = pygame.time.Clock()
    dt = 0

    #  Creating Group objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #  <Class>.<containers> = <groups>
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)

    # instantiating objects
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y, PLAYER_RADIUS)
    asteroidfield = AsteroidField()

    #  Main Game Loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    shot.kill()
                    asteroid.split()
                    log_event("asteroid_shot")
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print(f"Game Over!")
                sys.exit()

        for drawables in drawable:
            drawables.draw(screen)
        # print(f"player.x = {player.position[0]}\nplayer.y = {player.position[1]}")

        pygame.display.flip()
        delta_time = time.tick(60)
        dt = delta_time / 1000


if __name__ == "__main__":
    main()
