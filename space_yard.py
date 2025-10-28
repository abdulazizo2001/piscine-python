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

        # Get resource requirements
        req = ship_class.requirements
        metal_needed = req.metal * quantity
        crystal_needed = req.crystal * quantity

        # Format ship label (plural if needed)
        ship_label = ship_class.__name__ + ("s" if quantity != 1 else "")

        # Check available resources
        if available_metal < metal_needed:
            raise ResourceError(f"Not enough metal to build {quantity} {ship_label}")
        if available_crystal < crystal_needed:
            raise ResourceError(f"Not enough crystal to build {quantity} {ship_label}")

        # Add ships to the fleet
        fleet = self.dock[fleet_name]
        for _ in range(quantity):
            fleet.ships.append(ship_class())
