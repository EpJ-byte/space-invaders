import pygame

# ------------------------------------------------------  score class ------------------------------------------------------
class Score:
    def __init__(self):
        self.score = 0
        self.y = 760
        self.gray = (172, 172, 172)

        self.font = pygame.font.SysFont("serif", 20)
        self.game_over_text = self.font.render("GAME OVER", True, (0, 0, 0))
        self.score_text = self.font.render(f"SCORE: {self.score}", True, self.gray)

        self.shoot_sound = pygame.mixer.Sound('assets/shoot_sound.wav')
        self.death_sound = pygame.mixer.Sound('assets/death_sound.wav')
        self.game_over_sound = pygame.mixer.Sound('assets/game_over_sound.wav')

    def get_lives_text(self, lives):
        if lives == 3:
            hearts = '🖤🖤🖤'
        elif lives == 2:
            hearts = '🖤🖤'
        elif lives == 1:
            hearts = '🖤'
        else:
            hearts = 'NONE'
        lives_text = self.font.render(f"LIVES: {hearts}", True, self.gray)
        return lives_text

    def get_score_text(self):
        self.score_text = self.font.render(f"SCORE: {self.score}", True, self.gray)
