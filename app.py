from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from spaceships import Interceptor, Bomber, Cruiser, Frigate, Destroyer

# Dépôt en mémoire pour les flottes
class SpaceDockInMemoryRepository:
    def __init__(self):
        self.fleets = {}

    def load(self):
        return self.fleets

    def save(self, fleets):
        self.fleets = fleets

# ======== FastAPI ========
app = FastAPI()
repo = SpaceDockInMemoryRepository()

SHIP_TYPES = {
    "interceptor": Interceptor,
    "bomber": Bomber,
    "cruiser": Cruiser,
    "frigate": Frigate,
    "destroyer": Destroyer
}

# ======== Pydantic Model ========
class BuildShipsRequest(BaseModel):
    fleet_name: str
    ship_name: str
    quantity: int

# ======== Routes ========
@app.get("/")
def root():
    return {"message": "Server is running"}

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
