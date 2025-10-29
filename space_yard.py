from typing import Type
from dock import SpaceDock
from base_spaceships import Spaceship
from exceptions import ResourceError
from fleet import Fleet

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

        metal_needed = ship_class.metal_cost * quantity
        crystal_needed = ship_class.crystal_cost * quantity
        ship_label = ship_class.__name__ + ("s" if quantity != 1 else "")

        if available_metal < metal_needed:
            raise ResourceError(f"Not enough metal to build {quantity} {ship_label}")
        if available_crystal < crystal_needed:
            raise ResourceError(f"Not enough crystal to build {quantity} {ship_label}")

        fleet = self.dock.get_fleet(fleet_name)
        if fleet is None:
            from fleet import Fleet
            fleet = Fleet(name=fleet_name)
            self.dock.fleets[fleet_name] = fleet

        for _ in range(quantity):
            fleet.ships.append(ship_class())
