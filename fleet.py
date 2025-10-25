from base_spaceships import Battleship, Fighter

class Fleet:
    def __init__(self, name, ships):
        self.name = name
        self.ships = ships

    def get_all_alive_ships(self):
        return [ship for ship in self.ships if ship.is_alive]

    def get_alive_battleships(self):
        return [ship for ship in self.ships if isinstance(ship, Battleship) and ship.is_alive]

    def get_alive_fighters(self):
        return [ship for ship in self.ships if isinstance(ship, Fighter) and ship.is_alive]

    def get_report(self):
        alive_battleships = len([ship for ship in self.ships if isinstance(ship, Battleship) and ship.is_alive])
        dead_battleships = len([ship for ship in self.ships if isinstance(ship, Battleship) and not ship.is_alive])
        alive_fighters = len([ship for ship in self.ships if isinstance(ship, Fighter) and ship.is_alive])
        dead_fighters = len([ship for ship in self.ships if isinstance(ship, Fighter) and not ship.is_alive])

        return {
            'alive_battleships': alive_battleships,
            'dead_battleships': dead_battleships,
            'alive_fighters': alive_fighters,
            'dead_fighters': dead_fighters,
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
