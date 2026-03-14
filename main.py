import pygame
from asteroid import Asteroid
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_TURN_SPEED
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from shot import Shot
import sys

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()


updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
shots = pygame.sprite.Group()

Player.containers = (updatable, drawable)
Asteroid.containers = (asteroids, updatable, drawable)
Shot.containers = (shots, updatable, drawable)
#print(id(Shot))  # add this line
AsteroidField.containers = (updatable,)

dt = 0
player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
asteroid_field = AsteroidField()

score = 0

 
while True:
    log_state()
    for event in pygame.event.get():
       if event.type == pygame.QUIT:
              pygame.quit()
              exit()
    updatable.update(dt) 
    for asteroid in asteroids:
        if player.collides_with(asteroid):
            log_event("player_hit") 
            print(f"Game Over! Final Score: {score}") 
            sys.exit()       
        for shot in shots:
            if shot.collides_with(asteroid):
                log_event("asteroid_shot") 
                asteroid.split() 
                score += 1
                shot.kill()  
    screen.fill("black")
    for obj in drawable:
        obj.draw(screen)
    pygame.display.flip()
    dt = clock.tick(60) / 1000
    




