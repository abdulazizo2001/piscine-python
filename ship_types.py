# ship_types.py
from enum import Enum
from spaceships import Interceptor, Bomber, Frigate, Cruiser, Destroyer

class ShipType(Enum):
    INTERCEPTOR = Interceptor
    BOMBER = Bomber
    FRIGATE = Frigate
    CRUISER = Cruiser
    DESTROYER = Destroyer

def get_ship_class_by_name(name: str) -> ShipType:
    if not isinstance(name, str):
        raise ValueError("Invalid ship name")
    key = name.strip().replace("-", "_").replace(" ", "_").upper()
    try:
        return ShipType[key]
    except KeyError:
        raise ValueError(f"Unknown ship type: {name}")
