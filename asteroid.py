import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS,ASTEROID_MAX_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position , self.radius ,LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        rnd_angle = random.uniform(20,50)
        first_direction = self.velocity.rotate(rnd_angle)
        second_direction = self.velocity.rotate(-rnd_angle)

        smaller_asteroid = self.radius - ASTEROID_MIN_RADIUS

        first_asteroid = Asteroid(self.position.x, self.position.y, smaller_asteroid)
        second_asteroid = Asteroid(self.position.x, self.position.y, smaller_asteroid)

        first_asteroid.velocity = first_direction * 1.2
        second_asteroid.velocity = second_direction * 1.2




