# ------------------------------------------------------ setup ------------------------------------------------------
# imports ------------------------------------------------------
import pygame
import random
from player import Player
from enemy import Enemy
from enemies import Enemies
from score import Score

# pygame ------------------------------------------------------
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((600, 800))
clock = pygame.time.Clock()
delta_time = 0.1
running = True
game_over = False #this is to keep the game running while preventing actions

# space invaders ------------------------------------------------------
score = Score()
player = Player()

enemies = Enemies()
enemy_x = 231
enemy_y = 107
for _enemy_row in range(3):
    enemy_y += 43 #increment y by the total enemy height + a buffer of 15
    enemy_x = 231
    for _enemy in range(6):
        enemy = Enemy((enemy_x, enemy_y))
        enemies.children.append(enemy)
        enemy_x += 63 #increment x by the total enemy width + a buffer of 15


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
                score.shoot_sound.play()
            elif event.key == pygame.K_a:
                player.move_left(delta_time)
            elif event.key == pygame.K_d:
                player.move_right(delta_time)


    # rendering ------------------------------------------------------
    screen.fill((255, 255, 255))

    screen.blit(player.img, (player.x, player.y))
    player.hitbox = pygame.Rect(player.x, player.y, player.img.get_width(), player.img.get_height())
    for enemy in enemies.children:
        screen.blit(enemy.img, (enemy.x, enemy.y))
        enemy.hitbox = pygame.Rect(enemy.x, enemy.y, enemy.img.get_width(), enemy.img.get_height())


    # logic ------------------------------------------------------
    # collisions
    for shot in player.shots:
        if shot.y < 0: #remove the shot if it's offscreen
            player.shots.remove(shot)
        screen.blit(shot.img, (shot.x, shot.y)) #show bullet
        shot.hitbox = pygame.Rect(shot.x, shot.y, shot.img.get_width(), shot.img.get_height())
        shot.move(delta_time) #move it

        # detect all enemy collisions
        for enemy in enemies.children:
            collision = shot.hitbox.colliderect(enemy.hitbox)
            if collision:
                enemies.children.remove(enemy)
                player.shots.remove(shot)
                score.score += 10
                score.death_sound.play()

    for enemy in enemies.children:
        for shot in enemy.shots:
            if shot.y > 800:  # remove the shot if it's offscreen
                enemy.shots.remove(shot)
            screen.blit(shot.img, (shot.x, shot.y)) #show bullet
            shot.hitbox = pygame.Rect(shot.x, shot.y, shot.img.get_width(), shot.img.get_height())
            shot.move(delta_time) #move

            # detect player collisions
            collision = shot.hitbox.colliderect(player.hitbox)
            if collision:
                player.lives -= 1
                enemy.shots.remove(shot)
                # if the player is dead, game_over
                if player.lives == 0:
                    game_over = True
                    score.death_sound.play()

    # if there are no enemies, game_over
    if not enemies.children:
        game_over = True

    # determine the enemies speed
    num_dead_enemies = 18 - len(enemies.children)
    new_speed = num_dead_enemies * 30 + 250
    enemies.speed = new_speed
    if enemies.speed >= 420: #cap the enemy speed
        enemies.speed = 420

    # determine what direction to move the enemies in
    for enemy in enemies.children:
        if enemy.x >= 552:
            enemies.moving_right = False
        elif enemy.x <= 0:
            enemies.moving_right = True

    # move each of the enemies
    if not game_over:
        for enemy in enemies.children:
            enemy.speed = enemies.speed
            if enemies.moving_right:
                enemy.move_right(delta_time)
            else:
                enemy.move_left(delta_time)

    # get the enemy closest to the player
    shortest_enemy_distance = 600
    closest_enemy = None
    for enemy in enemies.children:
        enemy_distance = abs(enemy.x - player.x)
        if enemy_distance < shortest_enemy_distance:
            shortest_enemy_distance = enemy_distance
            closest_enemy = enemy

    # enemy shooting
    enemies.tally_shots()
    if enemies.shots < 3 and not game_over and enemies.children:
        closest_enemy.shoot() #shoot as close to the player as possible
        score.shoot_sound.play()
    elif enemies.shots < 6  and not game_over and enemies.children:
        random_enemy = random.choice(enemies.children)
        random_enemy.shoot() #random shooting to balance firing
        score.shoot_sound.play()

    # display score tab
    score.get_score_text()
    x = 590 - score.score_text.get_width()
    screen.blit(score.score_text, (x, score.y))
    lives_text = score.get_lives_text(player.lives)
    screen.blit(lives_text, (10, score.y))

    # if the game is over, display this text
    if game_over:
        x = 300 - score.game_over_text.get_width() / 2
        y = 400 - score.game_over_text.get_height() / 2
        screen.blit(score.game_over_text, (x, y))
        score.game_over_sound.play()
        pygame.mixer.stop()


    # screen maintenance ------------------------------------------------------
    pygame.display.flip()
    delta_time = clock.tick(60) / 1000
    delta_time = max(delta_time, 0.001)

pygame.quit()

#todo: add sounds

