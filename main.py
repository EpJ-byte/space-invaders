import pygame

# pygame setup ------------------------------------------------------
pygame.init()
screen = pygame.display.set_mode((600, 800))
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # rendering ------------------------------------------------------
    screen.fill((0, 0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

#todo: make the player
#todo: make the enemy
#todo: make score class
#todo: render multiple enemies at once
