import pygame
import sys
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height, paddle_sound=None, wall_sound=None, score_sound=None):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.ball = Ball(width // 2, height // 2, 7, 7, width, height,
                         paddle_sound=paddle_sound,
                         wall_sound=wall_sound,
                         score_sound=score_sound)

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.big_font = pygame.font.SysFont("Arial", 60)

        self.serve_delay = 0
        self.max_score = 5  # default win score
        self.waiting_for_replay = False  # track replay menu state

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)
        if keys[pygame.K_r] and not self.waiting_for_replay:
            self.reset_scores()

    def update(self):
        if self.waiting_for_replay:
            # Wait for replay input, handled in event loop in main.py
            return

        if self.is_game_over():
            self.waiting_for_replay = True
            return

        # Ball movement and collision
        if self.serve_delay > 0:
            self.serve_delay -= 1
        else:
            self.ball.move(self.player, self.ai)

            # scoring
            if self.ball.x <= 0:
                self.ai_score += 1
                self.ball.reset()
                self.serve_delay = 60
            elif self.ball.x + self.ball.width >= self.width:
                self.player_score += 1
                self.ball.reset()
                self.serve_delay = 60

        # AI movement
        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Draw scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

        # If game over, display winner and replay options
        if self.is_game_over():
            self.display_winner(screen)
            self.display_replay_menu(screen)

    def is_game_over(self):
        return self.player_score >= self.max_score or self.ai_score >= self.max_score

    def display_winner(self, screen):
        if self.player_score >= self.max_score:
            message = "Player Wins!"
        else:
            message = "AI Wins!"

        winner_text = self.big_font.render(message, True, WHITE)
        text_rect = winner_text.get_rect(center=(self.width // 2, self.height // 2 - 50))
        screen.blit(winner_text, text_rect)

    def display_replay_menu(self, screen):
        menu_text = self.font.render("Press 3, 5, 7 to play again or ESC to exit", True, WHITE)
        menu_rect = menu_text.get_rect(center=(self.width // 2, self.height // 2 + 50))
        screen.blit(menu_text, menu_rect)

    def handle_replay_input(self, event):
        """Call this from main.py event loop if waiting_for_replay is True."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_3:
                self.start_new_game(2)  # Best of 3 → first to 2 wins
            elif event.key == pygame.K_5:
                self.start_new_game(3)  # Best of 5 → first to 3 wins
            elif event.key == pygame.K_7:
                self.start_new_game(4)  # Best of 7 → first to 4 wins
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    def start_new_game(self, max_score):
        """Reset game state for a new match."""
        self.player_score = 0
        self.ai_score = 0
        self.max_score = max_score
        self.ball.reset()
        self.serve_delay = 60
        self.waiting_for_replay = False

    
