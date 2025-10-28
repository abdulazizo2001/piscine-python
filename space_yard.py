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

        req = ship_class.requirements
        metal_needed = req.metal * quantity
        crystal_needed = req.crystal * quantity

        ship_label = ship_class.__name__ + ("s" if quantity != 1 else "")

        if available_metal < metal_needed:
            raise ResourceError(f"Not enough metal to build {quantity} {ship_label}")
        if available_crystal < crystal_needed:
            raise ResourceError(f"Not enough crystal to build {quantity} {ship_label}")

        # Construction : ajouter les vaisseaux à la flotte
        for _ in range(quantity):
            self.dock.add_ship(fleet_name, ship_class())
