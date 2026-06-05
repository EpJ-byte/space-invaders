import pygame

# ------------------------------------------------------  player class ------------------------------------------------------
class Bullet(pygame.sprite.Sprite):
    def __init__(self, xy:tuple, creator:str):
        super().__init__()
        self.x = xy[0]
        self.y = xy[1]
        self.speed = 250

        self.img = pygame.image.load("assets/shot_image.png").convert()
        self.hitbox = pygame.Rect(self.x, self.y, self.img.get_width(), self.img.get_height())

        self.creator = creator #creator is a string of either 'player' or 'enemy'

    def move(self, delta):
        # determine what direction to move in
        if self.creator == "player":
            self.y -= self.speed * delta
        else:
            self.y += self.speed * delta
