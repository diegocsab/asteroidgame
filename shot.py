
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS
import pygame


class Shot(CircleShape):
    def __init__(self, x, y, velocity):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = velocity

    def update(self, dt):
        self.position += self.velocity * dt
    
    def draw(self, screen):
        #print(f"drawing shot at {self.position}") #debug
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)