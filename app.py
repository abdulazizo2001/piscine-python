from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from spaceships import Interceptor, Bomber, Cruiser, Frigate, Destroyer
from dock_repositories import SpaceDockFileRepository
from dock import SpaceDock
from ship_types import Battleship, Fighter

app = FastAPI()
repo = SpaceDockFileRepository("fleets.pickle")

SHIP_TYPES = {
    "interceptor": Interceptor,
    "bomber": Bomber,
    "cruiser": Cruiser,
    "frigate": Frigate,
    "destroyer": Destroyer
}

class BuildShipsRequest(BaseModel):
    metal_stock: int
    crystal_stock: int
    fleet_name: str
    ship_name: str
    quantity: int

@app.post("/ship", status_code=201)
def build_ships(req: BuildShipsRequest):
    ship_cls = SHIP_TYPES.get(req.ship_name.lower())
    if ship_cls is None:
        raise HTTPException(status_code=404, detail="Unknown ship type")

    cost = ship_cls.get_cost()
    total_metal = cost["metal"] * req.quantity
    total_crystal = cost["crystal"] * req.quantity

    if req.metal_stock < total_metal or req.crystal_stock < total_crystal:
        raise HTTPException(status_code=400, detail="Not enough resources")

    dock = repo.load()
    for _ in range(req.quantity):
        dock.add_ship(req.fleet_name, ship_cls())
    repo.save(dock)

    return {"message": f"{req.quantity} {req.ship_name} added to fleet {req.fleet_name}"}

@app.get("/ship/fleet/{fleet_name}")
def get_fleet_report(fleet_name: str):
    dock = repo.load()
    fleet = dock.get_fleet(fleet_name)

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
