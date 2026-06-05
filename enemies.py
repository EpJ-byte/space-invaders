from enemy import Enemy

# ------------------------------------------------------  enemy class ------------------------------------------------------
class Enemies:
    def __init__(self):
        self.children = []
        self.moving_right = False
        self.speed = 250
        self.shots = 0

    def tally_shots(self):
        self.shots = 0
        for enemy in self.children:
            for shot in enemy.shots:
                self.shots += 1