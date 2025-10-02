import pygame
from constants import *
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from player import *
from asteroid  import *
from asteroidfield import *

def main():
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers =(shots, updatable,drawable)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  
    clock = pygame.time.Clock()
    dt = 0
    y = SCREEN_HEIGHT / 2
    x = SCREEN_WIDTH / 2
    asteroid_field = AsteroidField()
    player = Player(x,y)


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
             return
        screen.fill("black")
        dt = clock.tick(60) /1000
        updatable.update(dt)
        for thing in drawable:
            thing.draw(screen)
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    asteroid.split()
                    shot.kill()
            if player.collides_with(asteroid):
                print("Game Over!")
                return
        pygame.display.flip()

if __name__ == "__main__":
    main()
