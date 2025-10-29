# space_yard.py
from exceptions import ResourceError

class SpaceYard:
    def __init__(self, dock):
        self.dock = dock
    
    def build_ship(self, fleet_name: str, ship_class, quantity: int, available_metal: int, available_crystal: int):
        total_metal_needed = ship_class.metal_cost * quantity
        total_crystal_needed = ship_class.crystal_cost * quantity
        
        # Vérification des ressources
        if available_metal < total_metal_needed or available_crystal < total_crystal_needed:
            raise ResourceError("Not enough metal or crystal to build the ships")
        
        # Ajouter les vaisseaux à la flotte
        fleet = self.dock.get_fleet(fleet_name)
        ship_name = ship_class.__name__.lower()
        
        # DEBUG
        print(f"DEBUG - Adding ship: fleet={fleet_name}, ship_name={ship_name}, quantity={quantity}")
        print(f"DEBUG - Before add_ship: fleet.ships = {dict(fleet.ships)}")
        
        fleet.add_ship(ship_name, quantity)  # ✅ UNE SEULE FOIS !
        
        print(f"DEBUG - After add_ship: fleet.ships = {dict(fleet.ships)}")