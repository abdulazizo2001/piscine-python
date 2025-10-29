# dock.py
from fleet import Fleet

class SpaceDock:
    def __init__(self):
        # Chaque flotte stockée ici
        self.fleets = {}

    def get_fleet(self, name: str) -> Fleet:
        """
        Récupère une flotte existante ou en crée une nouvelle.
        """
        if name not in self.fleets:
            self.fleets[name] = Fleet(name)
        return self.fleets[name]

    def add_ship(self, fleet_name: str, ship_class, quantity: int):
        """
        Ajoute un certain nombre de vaisseaux à une flotte donnée.
        - fleet_name : nom de la flotte
        - ship_class : classe du vaisseau (ex: Interceptor)
        - quantity : nombre à construire
        """
        fleet = self.get_fleet(fleet_name)

        # ✅ Corrigé : on récupère le nom du vaisseau à partir de la classe
        # Exemple : <class 'spaceships.Interceptor'> → 'interceptor'
        ship_name = getattr(ship_class, "__name__", str(ship_class)).lower()

        # Ajoute les vaisseaux dans la flotte
        fleet.add_ship(ship_name, quantity)

    def get_fleets_summary(self):
        """
        Retourne un résumé lisible du SpaceDock :
        { "default": {"interceptor": 100}, "attackers": {"bomber": 50} }
        """
        summary = {}
        for name, fleet in self.fleets.items():
            summary[name] = dict(fleet.ships)
        return summary
