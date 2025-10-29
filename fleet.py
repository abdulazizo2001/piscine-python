# fleet.py
class Fleet:
    def __init__(self, name):
        self.name = name
        self.ships = {}

    def add_ship(self, ship_name: str, quantity: int):
        """
        Ajoute des vaisseaux à la flotte.
        """
        self.ships[ship_name] = self.ships.get(ship_name, 0) + quantity

    def get_report(self):
        """
        Retourne un rapport synthétique sur les vaisseaux.
        """
        return {
            "alive_battleships": 0,
            "alive_fighters": self.ships.get("interceptor", 0) + self.ships.get("bomber", 0),
            "dead_battleships": 0,
            "dead_fighters": 0,
        }
