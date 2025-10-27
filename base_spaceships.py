from requirements import Requirements

class Spaceship:
    is_alive = True
    requirements: Requirements  # défini dans les sous-classes

    def __init__(self, attack=0, defense=0):
        self.attack = attack
        self.defense = defense

    def take_damages(self, damage: int):
        """Apply damage to the ship: decrease defense (min 0). If defense
        reaches 0, mark the ship as not alive. Raise ValueError if damage < 0."""
        if damage < 0:
            raise ValueError("damage must be non-negative")
        self.defense = max(0, self.defense - damage)
        if self.defense == 0:
            self.is_alive = False

    def fire_on(self, other: "Spaceship"):
        """Fire on another spaceship and apply damage equal to this ship's attack."""
        other.take_damages(self.attack)


class Battleship(Spaceship):
    """A heavy combat vessel inheriting from Spaceship."""
    pass


class Fighter(Spaceship):
    """A light agile ship inheriting from Spaceship."""
    pass
