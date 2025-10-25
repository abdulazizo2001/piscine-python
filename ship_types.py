from enum import Enum
from spaceships import Interceptor, Cruiser, Bomber, Destroyer, Frigate

class ShipType(Enum):
    INTERCEPTOR = Interceptor
    CRUISER = Cruiser
    BOMBER = Bomber
    DESTROYER = Destroyer
    FRIGATE = Frigate
