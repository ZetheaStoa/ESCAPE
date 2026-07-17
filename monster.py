import pygame


class Monster:

    def __init__(self, x, y):
        self.rect = pygame.Rect(x + 5, y + 5, 30, 30)
        self.direction = 1

        self.state = "patrol"

        self.chase_speed = 3
        self.patrol_speed = 2

    def patrol(self, walls):

        self.rect.x += self.patrol_speed * self.direction

        for wall in walls:
            if self.rect.colliderect(wall):

                if self.direction == 1:
                    self.rect.right = wall.left
                else:
                    self.rect.left = wall.right

                self.direction *= -1

    def chase(self, player, walls):

        dx = 0
        dy = 0

        if player.rect.centerx < self.rect.centerx:
            dx = -self.chase_speed

        elif player.rect.centerx > self.rect.centerx:
            dx = self.chase_speed

        if player.rect.centery < self.rect.centery:
            dy = -self.chase_speed

        elif player.rect.centery > self.rect.centery:
            dy = self.chase_speed

        # Move horizontally
        self.rect.x += dx

        for wall in walls:
            if self.rect.colliderect(wall):
                if dx > 0:
                    self.rect.right = wall.left
                elif dx < 0:
                    self.rect.left = wall.right

        # Move vertically
        self.rect.y += dy

        for wall in walls:
            if self.rect.colliderect(wall):
                if dy > 0:
                    self.rect.bottom = wall.top
                elif dy < 0:
                    self.rect.top = wall.bottom

    def can_see_player(self, player):

        distance = 180

        vision = pygame.Rect(
            self.rect.centerx - distance // 2,
            self.rect.centery - distance // 2,
            distance,
            distance,
        )

        return vision.colliderect(player.rect)

    def draw(self, screen, camera_x, camera_y):
        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (
                self.rect.x - camera_x,
                self.rect.y - camera_y,
                self.rect.width,
                self.rect.height,
            ),
        )
