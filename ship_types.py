from enum import Enum

class ShipType(Enum):
    INTERCEPTOR = "Interceptor"
    BOMBER = "Bomber"
    CRUISER = "Cruiser"
    FRIGATE = "Frigate"
    DESTROYER = "Destroyer"

def get_ship_class_by_name(name: str) -> ShipType:
    try:
        normalized = name.strip().upper()
        return ShipType[normalized]
    except KeyError:
        raise ValueError(f"Unknown ship type: {name}")
