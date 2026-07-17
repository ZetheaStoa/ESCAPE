import pygame
import os

pygame.init()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

path = os.path.join(BASE_DIR, "assets", "Girl_2", "Idle.png")

print(path)
print(os.path.exists(path))

player_sheet = pygame.image.load(path).convert_alpha()

player_image = player_sheet.subsurface((0, 0, 128, 128))

player_image = pygame.transform.scale(player_image, (40, 40))
