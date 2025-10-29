from fleet import Fleet

class SpaceDock:
    def __init__(self):
        self.fleets = {}

    def get_fleet(self, fleet_name: str):
        return self.fleets.get(fleet_name)

    def add_ships_to_fleet(self, fleet_name: str, ships):
        if fleet_name not in self.fleets:
            self.fleets[fleet_name] = Fleet(name=fleet_name)
        self.fleets[fleet_name] += ships
