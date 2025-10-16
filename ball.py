import pygame
import random
import math

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height,
                 paddle_sound=None, wall_sound=None, score_sound=None):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        
        # Sound references
        self.paddle_sound = paddle_sound
        self.wall_sound = wall_sound
        self.score_sound = score_sound

    def move(self, player=None, ai=None):
        vx = self.velocity_x
        vy = self.velocity_y
        steps = max(1, int(max(abs(vx), abs(vy))))
        step_x = vx / steps
        step_y = vy / steps

        for _ in range(steps):
            self.x += step_x
            self.y += step_y

            # Wall collisions
            if self.y <= 0:
                self.y = 0
                self.velocity_y *= -1
                step_y = self.velocity_y / steps
                if self.wall_sound:
                    self.wall_sound.play()
            elif self.y + self.height >= self.screen_height:
                self.y = self.screen_height - self.height
                self.velocity_y *= -1
                step_y = self.velocity_y / steps
                if self.wall_sound:
                    self.wall_sound.play()

            # Paddle collisions
            if player is not None and self.rect().colliderect(player.rect()):
                self.x = player.x + player.width
                self.velocity_x = abs(self.velocity_x)
                offset = (self.y + self.height / 2) - (player.y + player.height / 2)
                self.velocity_y = offset * 0.1
                if self.paddle_sound:
                    self.paddle_sound.play()
                break

            if ai is not None and self.rect().colliderect(ai.rect()):
                self.x = ai.x - self.width
                self.velocity_x = -abs(self.velocity_x)
                offset = (self.y + self.height / 2) - (ai.y + ai.height / 2)
                self.velocity_y = offset * 0.1
                if self.paddle_sound:
                    self.paddle_sound.play()
                break

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])
        if self.score_sound:
            self.score_sound.play()


    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)
