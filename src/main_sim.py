# Example file showing a basic pygame "game loop"
import pygame
import numpy as np

# pygame setup
pygame.init()
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_SIZE = (SCREEN_WIDTH, SCREEN_HEIGHT)
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

class Agent:
    def __init__(self, x, y, max_speed):
        self.position = np.array([float(x), float(y)])
        
        # On déclare la vélocité pour pouvori avoir non seulement la vitesse mais aussi la direction
        """
        Ici vu qu'on ne veux pas que les agents n'aie pas un seul point de départ, on definit une vélocité aléatoire
        comprise entre -1.0 et 1.0 pour x et y
        """
        self.velocity = np.array([np.random.uniform(-1.0, 1.0), np.random.uniform(-1.0, 1.0)])
        
        # Vitesse maximale (scaler)
        self.max_speed = max_speed
        
        # Accélération
        self.acceleration = np.array([0.0, 0.0])

    def update(self, agents, perception_radius):
        # On déclare la position actuelle
        self.position += self.velocity
        self.velocity += self.acceleration

    # def move(self, dx, dy):
    #     self.x += dx
    #     self.y += dy

    def draw(self, surface):
        pygame.draw.circle(surface, "white", (self.x, self.y), 10)
        
    def alignement(self, agents, perception_radius):
        # Placeholder for alignment behavior
        pass
    
    def cohesion(self, agents, perception_radius):
        # Placeholder for cohesion behavior
        pass

pygame.quit()