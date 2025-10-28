# fleet.py
from base_spaceships import Spaceship, Fighter, Battleship

class Fleet:
    def __init__(self, name: str, ships: list[Spaceship]):
        self.name = name
        self.ships = ships

    def __add__(self, other):
        if isinstance(other, Spaceship):
            self.ships.append(other)
        elif isinstance(other, (list, tuple)):
            for s in other:
                if isinstance(s, Spaceship):
                    self.ships.append(s)
                else:
                    raise TypeError("All items must be Spaceship instances")
        else:
            raise TypeError("Can only add a Spaceship or a list/tuple of Spaceship")
        return self

    def get_all_alive_ships(self):
        return [s for s in self.ships if getattr(s, "is_alive", False)]

    def get_alive_battleships(self):
        return [s for s in self.ships if isinstance(s, Battleship) and getattr(s, "is_alive", False)]

    def get_alive_fighters(self):
        return [s for s in self.ships if isinstance(s, Fighter) and getattr(s, "is_alive", False)]

    def get_report(self):
        alive_b = len(self.get_alive_battleships())
        alive_f = len(self.get_alive_fighters())
        dead_b = len([s for s in self.ships if isinstance(s, Battleship) and not getattr(s, "is_alive", False)])
        dead_f = len([s for s in self.ships if isinstance(s, Fighter) and not getattr(s, "is_alive", False)])
        return {
            "alive_battleships": alive_b,
            "alive_fighters": alive_f,
            "dead_battleships": dead_b,
            "dead_fighters": dead_f,
        }

    @property
    def alive_ships(self):
        return self.get_all_alive_ships()

    @property
    def alive_battleships(self):
        return self.get_alive_battleships()

    @property
    def alive_fighters(self):
        return self.get_alive_fighters()

    @property
    def report(self):
        return self.get_report()
