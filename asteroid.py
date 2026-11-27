import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
    
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
    
        log_event("asteroid_split")
    
        angle = random.uniform(20, 50)
    
        one = self.velocity.rotate(angle)
        two = self.velocity.rotate(-angle)
    
        new_radius = self.radius - ASTEROID_MIN_RADIUS
    
        asteroid_one = Asteroid(
            self.position.x,
            self.position.y,
            new_radius
        )
    
        asteroid_two = Asteroid(
            self.position.x,
            self.position.y,
            new_radius
        )
    
        asteroid_one.velocity = one * 1.2
        asteroid_two.velocity = two * 1.2