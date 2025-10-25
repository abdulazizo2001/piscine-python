
from base_spaceships import Fighter, Battleship, Spaceship

class Interceptor(Fighter):
    """Vaisseau Interceptor : hérite de Fighter, attaque 180, défense 1000. Double attaque contre les Fighters."""

    def __init__(self):
        super().__init__(attack=180, defense=1000)

    def fire_on(self, target):
        damage = self.attack * 2 if isinstance(target, Fighter) else self.attack
        target.take_damages(damage)


class Bomber(Fighter):
    """Vaisseau Bomber : hérite de Fighter, attaque 150, défense 2000. Double attaque contre les Battleships."""

    def __init__(self):
        super().__init__(attack=150, defense=2000)

    def fire_on(self, target):
        damage = self.attack * 2 if isinstance(target, Battleship) else self.attack
        target.take_damages(damage)


class Cruiser(Battleship):
    """Vaisseau Cruiser : hérite de Battleship, attaque 800, défense 3000."""

    def __init__(self):
        super().__init__(attack=800, defense=3000)


class Frigate(Battleship):
    """Vaisseau Frigate : hérite de Battleship, attaque 500, défense 2500. Double attaque contre les Fighters."""

    def __init__(self):
        super().__init__(attack=500, defense=2500)

    def fire_on(self, target):
        damage = self.attack * 2 if isinstance(target, Fighter) else self.attack
        target.take_damages(damage)


class Destroyer(Battleship):
    """Vaisseau Destroyer : hérite de Battleship, attaque 650, défense 5000. Double attaque contre les Battleships."""

    def __init__(self):
        super().__init__(attack=650, defense=5000)

    def fire_on(self, target):
        damage = self.attack * 2 if isinstance(target, Battleship) else self.attack
        target.take_damages(damage)
