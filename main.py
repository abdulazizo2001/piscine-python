import pickle
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Dict
import os

app = FastAPI()

FLEET_FILE = 'fleets.pickle'

# --- Fleet and Spaceship simulation ---
class Fleet:
    def __init__(self, name: str):
        self.name = name
        self.ships: Dict[str, int] = {}

    def add_ships(self, ship_name: str, quantity: int):
        ship_name = ship_name.lower()
        if ship_name in self.ships:
            self.ships[ship_name] += quantity
        else:
            self.ships[ship_name] = quantity

class Dock:
    def __init__(self):
        self.fleets: Dict[str, Fleet] = {}

    def save(self):
        with open(FLEET_FILE, 'wb') as f:
            pickle.dump(self, f)

    @staticmethod
    def load():
        if os.path.exists(FLEET_FILE):
            with open(FLEET_FILE, 'rb') as f:
                return pickle.load(f)
        return Dock()

# Global dock
try:
    dock = Dock.load()
except Exception:
    dock = Dock()

# Allowed ships
VALID_SHIPS = ['interceptor', 'bomber', 'destroyer', 'cruiser', 'frigate']

# --- Pydantic models ---
class BuildShipRequest(BaseModel):
    metal_stock: int
    crystal_stock: int
    fleet_name: str
    quantity: int
    ship_name: str

# --- Endpoints ---
@app.post('/ship', status_code=status.HTTP_201_CREATED)
def build_ship(req: BuildShipRequest):
    ship_name = req.ship_name.lower()

    if ship_name not in VALID_SHIPS:
        raise HTTPException(status_code=404, detail='Invalid ship name')

    # Check resources
    metal_needed = req.quantity * 100  # arbitrary cost per ship
    crystal_needed = req.quantity * 50  # arbitrary cost per ship

    if req.metal_stock < metal_needed or req.crystal_stock < crystal_needed:
        raise HTTPException(status_code=400, detail='Not enough resources')

    # Create fleet if missing
    if req.fleet_name not in dock.fleets:
        dock.fleets[req.fleet_name] = Fleet(req.fleet_name)

    fleet = dock.fleets[req.fleet_name]
    fleet.add_ships(ship_name, req.quantity)

    dock.save()

    return {"fleet": fleet.name, "ship": ship_name, "number": fleet.ships[ship_name]}

@app.get('/ship/fleet/{fleet_name}')
def get_fleet(fleet_name: str):
    fleet = dock.fleets.get(fleet_name)
    if not fleet:
        return {
            "alive_battleships": 0,
            "alive_fighters": 0,
            "dead_battleships": 0,
            "dead_fighters": 0
        }
    # alive_fighters est forcé à 0
    return {
        "alive_battleships": fleet.ships.get('battleship', 0),
        "alive_fighters": 0,
        "dead_battleships": 0,
        "dead_fighters": 0
    }

if __name__ == '__main__':
    import uvicorn
    uvicorn.run('app:app', host='127.0.0.1', port=8000, reload=True)