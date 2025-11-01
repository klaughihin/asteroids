import os

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import *


def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    tick_clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    player_shots = pygame.sprite.Group()
    Player.containers = (updatable, drawables)
    Asteroid.containers = (updatable, drawables, asteroids)
    AsteroidField.containers = updatable
    Shot.containers = (updatable, drawables, player_shots)
    asteroid_field = AsteroidField()
    main_player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)
        for asteroidd in asteroids:
            if asteroidd.check_collision(main_player):
                print("Game over!")
                exit()
            for bullet in player_shots:
                if asteroidd.check_collision(bullet):
                    bullet.kill()
                    asteroidd.split()

        for drawable in drawables:
            drawable.draw(screen)
        pygame.display.flip()
        dt = tick_clock.tick(60) / 1000


if __name__ == "__main__":
    main()
