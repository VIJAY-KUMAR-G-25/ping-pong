import pygame
from game.game_engine import GameEngine

# Initialize pygame/Start application
pygame.init()

pygame.mixer.init()

# Load sounds
PADDLE_SOUND = pygame.mixer.Sound("game/assets/paddle_hit.wav")
WALL_SOUND = pygame.mixer.Sound("game/assets/wall_bounce.wav")
SCORE_SOUND = pygame.mixer.Sound("game/assets/score.wav")

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game loop
engine = GameEngine(WIDTH, HEIGHT)

# Create game engine and pass sounds
engine = GameEngine(WIDTH, HEIGHT, PADDLE_SOUND, WALL_SOUND, SCORE_SOUND)

def main():
    running = True
    while running:
        SCREEN.fill(BLACK)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Replay menu input
            if engine.waiting_for_replay:
                engine.handle_replay_input(event)

        engine.handle_input()
        engine.update()
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
