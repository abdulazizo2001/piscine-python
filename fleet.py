class Fleet:
    def __init__(self, name: str):
        self.name = name
        self.ships = {}  # dict: ship_name -> quantity

    def add_ship(self, ship_name: str, quantity: int):  # <-- str ici
        self.ships[ship_name] = self.ships.get(ship_name, 0) + quantity

    def get_report(self):
        return {
            "alive_battleships": 0,
            "alive_fighters": sum(
                self.ships.get(ship, 0) for ship in ["interceptor", "bomber"]
            ),
            "dead_battleships": 0,
            "dead_fighters": 0,
        }
