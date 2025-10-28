from typing import Type
from dock import SpaceDock
from base_spaceships import Spaceship
from exceptions import ResourceError

class SpaceYard:
    def __init__(self, dock: SpaceDock) -> None:
        self.dock = dock

    def build_ship(
        self,
        fleet_name: str,
        ship_class: Type[Spaceship],
        quantity: int,
        available_metal: int,
        available_crystal: int,
    ) -> None:
        if quantity <= 0:
            return

        # Récupération des besoins en ressources
        req = ship_class.requirements
        metal_needed = req.metal * quantity
        crystal_needed = req.crystal * quantity

        # Nom du vaisseau au pluriel si nécessaire
        ship_label = ship_class.__name__ + ("s" if quantity != 1 else "")

        # Vérification des ressources disponibles
        if available_metal < metal_needed:
            raise ResourceError(f"Pas assez de métal pour construire {quantity} {ship_label}")
        if available_crystal < crystal_needed:
            raise ResourceError(f"Pas assez de cristal pour construire {quantity} {ship_label}")

        # Ajout des vaisseaux à la flotte
        fleet = self.dock[fleet_name]
        for _ in range(quantity):
            fleet.ships.append(ship_class())
