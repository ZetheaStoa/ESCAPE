import pygame
import sys

from settings import *
from map import level
from player import Player
from monster import Monster
from draw import (
    draw_map,
    draw_monster_and_player,
    draw_note_popup,
)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ESCAPE")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)
note_messages = [
    "Janitor's note:\nI heard footsteps in the science lab.",
    "Student's diary:\nSomething keeps knocking after midnight.",
    "Teacher's memo:\nDo NOT enter Room 203.",
]

# ---------- Build the map ----------
walls = []
game_keys = []
doors = []
notes = []
monster_spawn = None
player = None
exit_rect = None

current_note = None
show_note = False
has_key = False
door_open = False


for row_index, row in enumerate(level):
    for col_index, tile in enumerate(row):

        x = col_index * TILE_SIZE
        y = row_index * TILE_SIZE

        if tile == "#":
            walls.append(pygame.Rect(x, y, TILE_SIZE, TILE_SIZE))

        elif tile == "P":
            player = Player(x + 5, y + 5)

        elif tile == "E":
            exit_rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)

        elif tile == "K":
            game_keys.append(pygame.Rect(x + 10, y + 10, 20, 20))

        elif tile == "D":
            doors.append(pygame.Rect(x, y, TILE_SIZE, TILE_SIZE))

        elif tile == "N":
            notes.append(pygame.Rect(x + 10, y + 10, 20, 20))

        elif tile == "M":
            monster_spawn = (x, y)

monster = None

if monster_spawn:
    monster = Monster(monster_spawn[0], monster_spawn[1])

running = True


camera_x = 0
camera_y = 0

while running:

    # -------- Events --------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                show_note = False
                if show_note == False and event.key == pygame.K_ESCAPE:

                    running = False

            if event.key == pygame.K_e:

                # If note is already open, close it
                if show_note:
                    show_note = False

                else:
                    # Otherwise check if player is touching a note
                    for i, note in enumerate(notes):
                        if player.rect.colliderect(note):
                            current_note = note_messages[i]
                            show_note = True
                            break

                for door in doors[:]:
                    interaction_rect = player.rect.inflate(20, 20)

                    if interaction_rect.colliderect(door):

                        if has_key:
                            doors.remove(door)
                            door_open = True
                            print("Door unlocked!")

                        else:
                            print("The door is locked.")

    # -------- Input --------
    keys = pygame.key.get_pressed()

    dx = 0
    dy = 0

    if keys[pygame.K_LEFT]:
        dx = -player.speed

    if keys[pygame.K_RIGHT]:
        dx = player.speed

    if keys[pygame.K_UP]:
        dy = -player.speed

    if keys[pygame.K_DOWN]:
        dy = player.speed

    if not show_note:
        player.move(dx, dy, walls + doors)

        camera_x = player.rect.centerx - WIDTH // 2
        camera_y = player.rect.centery - HEIGHT // 2

    for key in game_keys[:]:
        if player.rect.colliderect(key):
            game_keys.remove(key)
            has_key = True

    if monster:

        if monster.can_see_player(player):
            monster.state = "chase"
        else:
            monster.state = "patrol"

        if monster.state == "patrol":
            monster.patrol(walls)

        elif monster.state == "chase":
            monster.chase(player, walls)

    if monster and player.rect.colliderect(monster.rect):
        print("GAME OVER")
        running = False

    draw_map(
        screen,
        walls,
        game_keys,
        doors,
        notes,
        exit_rect,
        camera_x,
        camera_y,
    )

    draw_monster_and_player(
        screen,
        monster,
        player,
        camera_x,
        camera_y,
    )

    draw_note_popup(
        screen,
        font,
        show_note,
        current_note,
    )

    if has_key:
        key_text = font.render("Key: Collected", True, (255, 255, 0))
        screen.blit(key_text, (20, 20))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
