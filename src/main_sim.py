# Example file showing a basic pygame "game loop"
import pygame
import numpy as np


AGENT_RADIUS_UI = 10 # Rayon d'affichage de l'agent en pixels
AGENT_PERCEPTION_RADIUS = 70 # Iici c'est le champ de vision de l'agent en pixels

SEPARATION_RADIUS = 30.0 # Distance de danger immédiat (30 pixels)
SEPARATION_WEIGHT = 2.0  # Poids/intensité de la force de répulsion

class Agent:
    def __init__(self, x, y, max_speed,color=(255, 255, 255)):
        self.position = np.array([float(x), float(y)])
        
        # On déclare la véloicté pour pouvori avoir non seulement la vitesse mais aussi la direction
        """
        Ici vu qu'on ne veux pas que les agents n'aie pas un seul point de départ, on definit une vélocité aléatoire
        comprise entre -1.0 et 1.0 pour x et y
        """
        self.velocity = np.array([np.random.uniform(-1.0, 1.0), np.random.uniform(-1.0, 1.0)])
        
        # Vitesse maximale (scaler)
        self.max_speed = max_speed
        
        # Accélération
        self.acceleration = np.array([0.0, 0.0])
        
        self.color = color

    def _handle_borders(self, width, height):
        # Gère les borrds X (wrap-around)
        if self.position[0] < 0:
            self.position[0] = width
        elif self.position[0] > width:
            self.position[0] = 0

        # Gère les bordds Y (wrap-around)
        if self.position[1] < 0:
            self.position[1] = height
        elif self.position[1] > height:
            self.position[1] = 0

    def update(self, agents, perception_radius):
        # On calcule la force de séparation (et donc on met à jour l'accélération ce qui va modifier ainsi toute la chaine : acc - velocity - position)
        force_sep = self.separation(agents) 
        self.acceleration += force_sep
        
        
        # L'accélération modifie la vélocité
        self.velocity += self.acceleration
        
        # Maintenant limitons la velocité à la vitesse maximale
        # On calcule d'abord la norme (longueur) de la vélocité (qui correspond à la vitesse)
        speed = np.linalg.norm(self.velocity)
        if speed > self.max_speed:
            self.velocity = self.velocity / speed * self.max_speed
            
        # La velocité fait varier la position
        self.position += self.velocity
        
        # Maintenant on utilise notre fonction de handle borders qui va gerer les bors d'écran
        # On passe les constantes d'écran pour qu'elles soient disponibles
        self._handle_borders(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # et enfin on reinitialise l'accélération à 0 pour le prochain frame
        self.acceleration = np.array([0.0, 0.0])

    # def move(self, dx, dy):
    #     self.x += dx
    #     self.y += dy

    def draw(self, surface):
        center_x = int(self.position[0])
        center_y = int(self.position[1])
        
        # ON affiche la perception del'agent.. ça nous permet apres de savoir si la cible est à l'interieur ou pas
        pygame.draw.circle(surface, (50, 50, 50), (center_x, center_y), AGENT_PERCEPTION_RADIUS, 1)
        
        # et enfin on affiche l'agent lui même
        pygame.draw.circle(surface, self.color, (center_x, center_y), AGENT_RADIUS_UI)
        
        
    def separation(self, agents):
        steering = np.array([0.0, 0.0])
        count = 0

        # 1. Boucle sur tous les autres agents
        for neighbor in agents:
            # On ignore l'agent lui-même
            if neighbor is not self:
                # Calculer la distance
                distance = np.linalg.norm(self.position - neighbor.position)

                # 2. Filtrer les voisins dans la zone de danger
                if distance < SEPARATION_RADIUS:
                    # Plus la distance est petite, plus la force doit être grande (inversement proportionnelle)
                    
                    # Vecteur qui va de 'neighbor' à 'self' (vecteur de direction pour s'éloigner)
                    diff = self.position - neighbor.position
                    
                    # Pondération par l'inverse de la distance (pour que ce soit plus fort près du voisin)
                    # On divise par distance pour avoir un vecteur unitaire, puis par distance pour la pondération
                    # Si distance est très petite, diff/distance devient très grand (force inverse)
                    diff_normalized = diff / distance
                    
                    # La force réelle (plus petit diviseur = plus grande force)
                    repulsion_force = diff_normalized / distance
                    
                    steering += repulsion_force
                    count += 1

        # 3. Application du Poids et de la Limitation
        if count > 0:
            steering /= count # Force moyenne
            
            # Normaliser la force moyenne (longueur = 1) et multiplier par max_speed pour avoir la vélocité désirée
            # Note: Si la force moyenne est nulle, norm retourne 0, donc on vérifie
            if np.linalg.norm(steering) > 0:
                steering = steering / np.linalg.norm(steering) * self.max_speed
            
            # Le véritable 'steering' est l'accélération (différence entre la vélocité désirée et la vélocité actuelle)
            steering -= self.velocity
            
            # Enfin, appliquer le poids de la règle
            steering *= SEPARATION_WEIGHT
            
        return steering
    
    def alignement(self, agents, perception_radius):
        # Placeholder for alignment behavior
        pass
    
    def cohesion(self, agents, perception_radius):
        # Placeholder for cohesion behavior
        pass

# pygame setup
pygame.init()
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_SIZE = (SCREEN_WIDTH, SCREEN_HEIGHT)
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()
running = True

# Agent parameters
NUM_AGENTS = 25
all_agents = []
all_agents.append(Agent(
    np.random.uniform(0, SCREEN_WIDTH),
    np.random.uniform(0, SCREEN_HEIGHT),
    max_speed=3.0,
    color=(0, 255, 0) # Vert ! (R, G, B)
))
for _ in range(NUM_AGENTS-1):
    start_x = np.random.uniform(0, SCREEN_WIDTH)
    start_y = np.random.uniform(0, SCREEN_HEIGHT)
    all_agents.append(Agent(start_x, start_y, max_speed=3.0))

while running:
    
    # Boucle sur les agents
    for agent in all_agents:
        # L'agent calcule les forces (Séparation, Alignement, Cohésion) 
        # et met à jour sa vélocité et sa position.
        
        # On doit lui passer la liste complète des agents pour qu'il puisse "voir" ses voisins.
        # Le paramètre 'perception_radius' sera utilisé à l'intérieur de la méthode Agent.update()
        agent.update(all_agents, perception_radius=AGENT_PERCEPTION_RADIUS) 
        
        # REMARQUE IMPORTANTE : L'Accélération (forces) doit être calculée 
        # et appliquée AVANT l'appel de agent.update() si vous la séparez, 
        # ou à l'intérieur de agent.update() comme nous l'avons recommandé.
    
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER YOUR GAME HERE
    for agent in all_agents:
        agent.draw(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60


pygame.quit()