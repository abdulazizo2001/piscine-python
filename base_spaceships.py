from requirements import Requirements

class Spaceship:
    requirements: Requirements

    def __init__(self, attack=0, defense=0):
        self.attack = attack
        self.defense = defense
        self.alive = True

    def take_damages(self, damage: int):
        if damage < 0:
            raise ValueError("damage must be non-negative")
        self.defense = max(0, self.defense - damage)
        if self.defense == 0:
            self.alive = False

    def fire_on(self, other: "Spaceship"):
        other.take_damages(self.attack)

class Fighter(Spaceship):
    @staticmethod
    def get_cost():
        return {"metal": 1000, "crystal": 500}

class Battleship(Spaceship):
    @staticmethod
    def get_cost():
        return {"metal": 5000, "crystal": 3000}
