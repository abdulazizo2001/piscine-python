class SpaceDock:
    def __init__(self):
        self.fleets = {}

    def add_ship(self, fleet_name: str, ship):
        self.fleets.setdefault(fleet_name, []).append(ship)

    def get_fleet(self, fleet_name: str):
        return self.fleets.get(fleet_name, [])
