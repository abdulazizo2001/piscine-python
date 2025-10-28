from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# ===============================
# Classes de vaisseaux
# ===============================
class Spaceship:
    def __init__(self, attack: int, defense: int):
        self.attack = attack
        self.defense = defense
        self.alive = True

    def take_damages(self, amount: int):
        self.defense -= amount
        if self.defense <= 0:
            self.alive = False

class Fighter(Spaceship):
    pass

class Battleship(Spaceship):
    pass

# Bonus vs types
class BattleshipKiller:
    def fire_on(self, other: Spaceship):
        damage = self.attack * 2 if isinstance(other, Battleship) else self.attack
        other.take_damages(damage)
        return other

class FighterKiller:
    def fire_on(self, other: Spaceship):
        damage = self.attack * 2 if isinstance(other, Fighter) else self.attack
        other.take_damages(damage)
        return other

class Interceptor(FighterKiller, Fighter):
    def __init__(self):
        super().__init__(attack=180, defense=1000)

class Bomber(BattleshipKiller, Fighter):
    def __init__(self):
        super().__init__(attack=150, defense=2000)

class Cruiser(Battleship):
    def __init__(self):
        super().__init__(attack=800, defense=3000)

class Frigate(FighterKiller, Battleship):
    def __init__(self):
        super().__init__(attack=500, defense=2500)

class Destroyer(BattleshipKiller, Battleship):
    def __init__(self):
        super().__init__(attack=650, defense=5000)

# ===============================
# Dépôt en mémoire pour les flottes
# ===============================
class SpaceDockInMemoryRepository:
    def __init__(self):
        self.fleets = {}

    def load(self):
        return self.fleets

    def save(self, fleets):
        self.fleets = fleets

# ===============================
# FastAPI
# ===============================
app = FastAPI()
repo = SpaceDockInMemoryRepository()

SHIP_TYPES = {
    "interceptor": Interceptor,
    "bomber": Bomber,
    "cruiser": Cruiser,
    "frigate": Frigate,
    "destroyer": Destroyer
}

class BuildShipsRequest(BaseModel):
    fleet_name: str
    ship_name: str
    quantity: int

# Route GET pour obtenir la flotte
@app.get("/ship/fleet/{fleet_name}")
def get_fleet_report(fleet_name: str):
    fleets = repo.load()
    fleet = fleets.get(fleet_name, [])
    alive_battleships = sum(1 for s in fleet if isinstance(s, Battleship) and s.alive)
    alive_fighters = sum(1 for s in fleet if isinstance(s, Fighter) and s.alive)
    dead_battleships = sum(1 for s in fleet if isinstance(s, Battleship) and not s.alive)
    dead_fighters = sum(1 for s in fleet if isinstance(s, Fighter) and not s.alive)
    return {
        "alive_battleships": alive_battleships,
        "alive_fighters": alive_fighters,
        "dead_battleships": dead_battleships,
        "dead_fighters": dead_fighters
    }

# Route POST pour construire des vaisseaux
@app.post("/ship")
def build_ships(req: BuildShipsRequest):
    ship_cls = SHIP_TYPES.get(req.ship_name.lower())
    if ship_cls is None:
        raise HTTPException(status_code=404, detail="Unknown ship type")

    fleets = repo.load()
    fleet = fleets.setdefault(req.fleet_name, [])
    for _ in range(req.quantity):
        fleet.append(ship_cls())
    repo.save(fleets)
    return {"message": f"{req.quantity} {req.ship_name} added to fleet {req.fleet_name}"}

# Route racine
@app.get("/")
def root():
    return {"message": "Server is running"}
