import pygame
from bullet import Bullet

# ------------------------------------------------------  enemy class ------------------------------------------------------
class Enemy(pygame.sprite.Sprite):
    def __init__(self, xy: tuple):
        super().__init__()
        self.x = xy[0]
        self.y = xy[1]
        self.status = 'alive'
        self.speed = 200

        self.img = pygame.image.load("assets/enemy_image.png").convert()
        self.hitbox = pygame.Rect(self.x, self.y, self.img.get_width(), self.img.get_height())

        self.shots = []

    def shoot(self):
        bullet = Bullet(xy=(self.x + 24, self.y + 28), creator="enemy")
        self.shots.append(bullet)

    def move_left(self, delta):
        speed = self.speed * delta
        self.x -= speed

    def move_right(self, delta):
        speed = self.speed * delta
        self.x += speed