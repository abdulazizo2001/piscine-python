# space_yard.py
from exceptions import ResourceError

class SpaceYard:
    """
    Simule le chantier spatial pour construire des vaisseaux.
    """
    def __init__(self, dock):
        self.dock = dock  # Instance de SpaceDock

    def build_ship(self, fleet_name: str, ship_class, quantity: int,
                   available_metal: int, available_crystal: int):
        """
        Construit des vaisseaux si les ressources sont suffisantes.
        """
        metal_needed = ship_class.metal_cost * quantity
        crystal_needed = ship_class.crystal_cost * quantity

        # Vérification des ressources
        if available_metal < metal_needed or available_crystal < crystal_needed:
            raise ResourceError(
                f"Not enough resources: need {metal_needed} metal and {crystal_needed} crystal"
            )

        # Récupère la flotte ou la crée si nécessaire
        fleet = self.dock.get_fleet(fleet_name)

        # Ajoute les vaisseaux à la flotte
        ship_name = ship_class.__name__.lower()  # nom normalisé en minuscule
        fleet.add_ship(ship_name, quantity)
