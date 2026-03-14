from circleshape import CircleShape
import pygame
import random
from logger import log_event
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH, PLAYER_RADIUS, PLAYER_SPEED, PLAYER_TURN_SPEED

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill() # remove the current asteroid
        if self.radius <= ASTEROID_MIN_RADIUS:
            return # don't split if it's too small
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        new_velocity1 = self.velocity.rotate(new_angle)
        new_velocity2 = self.velocity.rotate(-new_angle)
        new_radius = self.radius / 2
        Asteroid(self.position.x, self.position.y, new_radius).velocity = new_velocity1 * 1.2
        Asteroid(self.position.x, self.position.y, new_radius).velocity = new_velocity2 * 1.2



