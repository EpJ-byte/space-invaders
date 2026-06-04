# ------------------------------------------------------ setup ------------------------------------------------------
# imports ------------------------------------------------------
import pygame
from player import Player
from enemy import Enemy
from score import Score

# pygame ------------------------------------------------------
pygame.init()
screen = pygame.display.set_mode((600, 800))
clock = pygame.time.Clock()
delta_time = 0.1
running = True
game_over = False #this is to keep the game running while preventing actions

# space invaders ------------------------------------------------------
player = Player()
enemies = []
enemy = Enemy() # this part will be changed to add multiple enemies later
enemies.append(enemy)

font = pygame.font.SysFont("serif", 20)
score = Score()


# ------------------------------------------------------ game loop ------------------------------------------------------
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # movement events
        elif event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_SPACE:
                player.shoot()
                enemy.shoot()
            elif event.key == pygame.K_a:
                player.move_left(delta_time)
            elif event.key == pygame.K_d:
                player.move_right(delta_time)


    # rendering ------------------------------------------------------
    screen.fill((255, 255, 255))

    screen.blit(player.img, (player.x, player.y))
    player.hitbox = pygame.Rect(player.x, player.y, player.img.get_width(), player.img.get_height())
    for enemy in enemies:
        screen.blit(enemy.img, (enemy.x, enemy.y))
        enemy.hitbox = pygame.Rect(enemy.x, enemy.y, enemy.img.get_width(), enemy.img.get_height())


    # logic ------------------------------------------------------
    for shot in player.shots:
        if shot.y < 0: #remove the shot if it's offscreen
            player.shots.remove(shot)
        screen.blit(shot.img, (shot.x, shot.y)) #show bullet
        shot.hitbox = pygame.Rect(shot.x, shot.y, shot.img.get_width(), shot.img.get_height())
        shot.move(delta_time) #move it

        # detect all enemy collisions
        for enemy in enemies:
            collision = shot.hitbox.colliderect(enemy.hitbox)
            if collision:
                enemies.remove(enemy)
                player.shots.remove(shot)

    for enemy in enemies:
        for shot in enemy.shots:
            if shot.y > 800:  # remove the shot if it's offscreen
                player.shots.remove(shot)
            screen.blit(shot.img, (shot.x, shot.y)) #show bullet
            shot.hitbox = pygame.Rect(shot.x, shot.y, shot.img.get_width(), shot.img.get_height())
            shot.move(delta_time) #move

            # detect player collisions
            collision = shot.hitbox.colliderect(player.hitbox)
            if collision:
                player.lives -= 1
                enemy.shots.remove(shot)
                if player.lives == 0:
                    game_over = True

    # if the game is over, display this text
    if game_over:
        game_over_text = font.render("GAME OVER", True, (127, 127, 127))
        x = 300 - game_over_text.get_width() / 2
        y = 400 - game_over_text.get_height() / 2
        screen.blit(game_over_text, (x, y))


    # screen maintenance ------------------------------------------------------
    pygame.display.flip()
    delta_time = clock.tick(60) / 1000
    delta_time = max(delta_time, 0.001)

pygame.quit()

#todo: make score class
#todo: implement score class
#todo: create and handle multiple enemies
#todo: add sounds

