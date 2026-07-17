import pygame
from settings import *


def draw_map(
    screen,
    walls,
    game_keys,
    doors,
    notes,
    exit_rect,
    camera_x,
    camera_y,
):

    screen.fill(BACKGROUND)

    for wall in walls:
        pygame.draw.rect(
            screen,
            WALL,
            (wall.x - camera_x, wall.y - camera_y, wall.width, wall.height),
        )

    for key in game_keys:
        pygame.draw.rect(
            screen,
            (255, 215, 0),
            (key.x - camera_x, key.y - camera_y, key.width, key.height),
        )

    for door in doors:
        pygame.draw.rect(
            screen,
            (139, 69, 19),
            (door.x - camera_x, door.y - camera_y, door.width, door.height),
        )

    for note in notes:
        pygame.draw.rect(
            screen,
            (255, 255, 255),
            (note.x - camera_x, note.y - camera_y, note.width, note.height),
        )

    pygame.draw.rect(
        screen,
        EXIT,
        (
            exit_rect.x - camera_x,
            exit_rect.y - camera_y,
            exit_rect.width,
            exit_rect.height,
        ),
    )


def draw_monster_and_player(screen, monster, player, camera_x, camera_y):

    if monster:
        monster.draw(screen, camera_x, camera_y)

    pygame.draw.rect(
        screen,
        PLAYER,
        (
            player.rect.x - camera_x,
            player.rect.y - camera_y,
            player.rect.width,
            player.rect.height,
        ),
    )


def draw_note_popup(screen, font, show_note, current_note):

    if not show_note:
        return

    pygame.draw.rect(screen, (20, 20, 20), (120, 150, 560, 250))
    pygame.draw.rect(screen, (255, 255, 255), (120, 150, 560, 250), 3)

    lines = current_note.split("\n")

    for i, line in enumerate(lines):
        text = font.render(line, True, (255, 255, 255))
        screen.blit(text, (150, 190 + i * 40))
