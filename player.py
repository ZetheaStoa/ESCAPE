import pygame


class Player:

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.speed = 5

    def move(self, dx, dy, walls):

        self.rect.x += dx

        for wall in walls:
            if self.rect.colliderect(wall):
                self.rect.x -= dx

        self.rect.y += dy

        for wall in walls:
            if self.rect.colliderect(wall):
                self.rect.y -= dy

    def draw(self, screen, colour):
        pygame.draw.rect(screen, colour, self.rect)
