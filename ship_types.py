from enum import Enum

# Classes de vaisseaux
class Interceptor:
    metal_cost = 1000
    crystal_cost = 500
    def __init__(self):
        self.alive = True

class Bomber:
    metal_cost = 5000
    crystal_cost = 2500
    def __init__(self):
        self.alive = True

class Destroyer:
    metal_cost = 10000
    crystal_cost = 5000
    def __init__(self):
        self.alive = True

class Cruiser:
    metal_cost = 25000
    crystal_cost = 12500
    def __init__(self):
        self.alive = True

class Frigate:
    metal_cost = 50000
    crystal_cost = 25000
    def __init__(self):
        self.alive = True


# Enum pour gérer la correspondance avec les noms
class ShipEnum(Enum):
    interceptor = Interceptor
    bomber = Bomber
    destroyer = Destroyer
    cruiser = Cruiser
    frigate = Frigate


def get_ship_class_by_name(name: str) -> ShipEnum:
    """
    Retourne la classe du vaisseau correspondant à son nom.
    Sensible à la casse, accepte minuscule ou majuscule.
    """
    name_lower = name.lower()
    try:
        return ShipEnum[name_lower]
    except KeyError:
        raise ValueError(f"Unknown ship type: {name}")
return SHIP_CLASSES[name]  # <-- retourne directement la classe