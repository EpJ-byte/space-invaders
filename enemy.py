import pygame
from bullet import Bullet

# ------------------------------------------------------  enemy class ------------------------------------------------------
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.x = 300
        self.y = 400
        self.status = 'alive'

        self.img = pygame.image.load("assets/enemy_image.png").convert()
        self.hitbox = pygame.Rect(self.x, self.y, self.img.get_width(), self.img.get_height())

        self.shots = []

    def shoot(self):
        bullet = Bullet(xy=(self.x + 24, self.y + 28), creator="enemy")
        self.shots.append(bullet)
