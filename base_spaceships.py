class Spaceship:
    def __init__(self, hp: int = 100):
        self.hp = hp

    def is_alive(self):
        return self.hp > 0

class Fighter(Spaceship):
    type = "fighter"

class Battleship(Spaceship):
    type = "battleship"
