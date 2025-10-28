from base_spaceships import Spaceship, Fighter, Battleship

# Bonus vs types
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

# ======= Classes de vaisseaux =======
class Interceptor(FighterKiller, Fighter):
    def __init__(self):
        super().__init__(attack=180, defense=1000)

class Bomber(BattleshipKiller, Fighter):
    def __init__(self):
        super().__init__(attack=150, defense=2000)

class Cruiser(Battleship):
    def __init__(self):
        super().__init__(attack=800, defense=3000)

class Frigate(FighterKiller, Battleship):
    def __init__(self):
        super().__init__(attack=500, defense=2500)

class Destroyer(BattleshipKiller, Battleship):
    def __init__(self):
        super().__init__(attack=650, defense=5000)
