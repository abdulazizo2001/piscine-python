from spaceships import Interceptor, Bomber, Cruiser, Frigate, Destroyer

SHIP_TYPES = {
    "interceptor": Interceptor,
    "bomber": Bomber,
    "cruiser": Cruiser,
    "frigate": Frigate,
    "destroyer": Destroyer,
}

def get_ship_class_by_name(name: str):
    ship_name = name.lower()
    if ship_name in SHIP_TYPES:
        return SHIP_TYPES[ship_name]
    raise ValueError(f"Unknown ship type: {name}")
