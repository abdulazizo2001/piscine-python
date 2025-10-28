from base_spaceships import Spaceship, Fighter, Battleship
from requirements import Requirements

class BattleshipKiller:
    def fire_on(self, other: Spaceship):
        damage = self.attack * 2 if isinstance(other, Battleship) else self.attack
        other.take_damages(damage)
        return other

class FighterKiller:
    def fire_on(self, other: Spaceship):
        damage = self.attack * 2 if isinstance(other, Fighter) else self.attack
        other.take_damages(damage)
        return other

class Interceptor(FighterKiller, Fighter):
    requirements = Requirements(1000, 200)
    def __init__(self):
        super().__init__(attack=180, defense=1000)

class Bomber(BattleshipKiller, Fighter):
    requirements = Requirements(2500, 400)
    def __init__(self):
        super().__init__(attack=150, defense=2000)

class Cruiser(Battleship):
    requirements = Requirements(25000, 10000)
    def __init__(self):
        super().__init__(attack=800, defense=3000)

class Frigate(FighterKiller, Battleship):
    requirements = Requirements(10000, 10000)
    def __init__(self):
        super().__init__(attack=500, defense=2500)

class Destroyer(BattleshipKiller, Battleship):
    requirements = Requirements(35000, 20000)
    def __init__(self):
        super().__init__(attack=650, defense=5000)
