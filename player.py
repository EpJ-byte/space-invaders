import pygame
from bullet import Bullet

# ------------------------------------------------------  player class ------------------------------------------------------
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.x = 300
        self.y = 700
        self.speed = 300
        self.lives = 3

        self.img = pygame.image.load("assets/player_image.png").convert()
        self.hitbox = pygame.Rect(self.x, self.y, self.img.get_width(), self.img.get_height())

        self.shots = []

    def shoot(self):
        bullet = Bullet(xy=(self.x + 20, self.y), creator="player")
        self.shots.append(bullet)

    # move functions will prevent movement after a certain point
    def move_left(self, delta):
        if self.x <= 0:
            return
        speed = self.speed * delta
        self.x -= speed

    def move_right(self, delta):
        if self.x >= 600:
            return
        speed = self.speed * delta
        self.x += speed


