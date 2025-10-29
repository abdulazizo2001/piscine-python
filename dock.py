# dock.py
from fleet import Fleet

class SpaceDock:
    """
    Gère l'ensemble des flottes et leurs vaisseaux.
    """
    def __init__(self):
        # Dictionnaire des flottes { fleet_name: Fleet }
        self.fleets = {}

    def get_fleet(self, name: str) -> Fleet:
        """
        Récupère une flotte existante ou la crée si elle n'existe pas encore.
        """
        if name not in self.fleets:
            self.fleets[name] = Fleet(name)
        return self.fleets[name]

    def add_ship(self, fleet_name: str, ship_name: str, quantity: int):
        """
        Ajoute des vaisseaux à une flotte donnée.
        """
        if fleet_name not in self.fleets:
            self.fleets[fleet_name] = Fleet(fleet_name)
        fleet = self.fleets[fleet_name]
        fleet.add_ship(ship_name, quantity)

    def get_all_fleets(self):
        """
        Retourne l'état actuel de toutes les flottes sous forme de dictionnaire.
        (utile pour les tests de validation)
        """
        return {name: fleet.ships for name, fleet in self.fleets.items()}
