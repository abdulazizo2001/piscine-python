from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from ship_types import SHIP_TYPES
from dock_repositories import SpaceDockFileRepository
from space_yard import SpaceYard
from exceptions import ResourceError

app = FastAPI()
PICKLE_FILE = "fleets.pickle"
repo = SpaceDockFileRepository(PICKLE_FILE)

class ShipRequest(BaseModel):
    metal_stock: int
    crystal_stock: int
    fleet_name: str
    quantity: int
    ship_name: str

@app.get("/ship/fleet/{fleet_name}")
def get_fleet_status(fleet_name: str):
    dock = repo.load()
    fleet = dock.get_fleet(fleet_name)
    if fleet is None or not hasattr(fleet, 'report'):
        raise HTTPException(status_code=404, detail="Fleet not found")
    return fleet.report

@app.post("/ship", status_code=201)
def build_ship(req: ShipRequest):
    dock = repo.load()
    if "default" not in dock.fleets:
        dock.fleets["default"] = Fleet(name="default")
    ship_type = req.ship_name.lower()

    if ship_type not in SHIP_TYPES:
        raise HTTPException(status_code=404, detail="Invalid ship type")

    ship_class = SHIP_TYPES[ship_type]
    yard = SpaceYard(dock)

    try:
        yard.build_ship(
            req.fleet_name,
            ship_class,
            req.quantity,
            req.metal_stock,
            req.crystal_stock
        )
        repo.save(dock)
    except ResourceError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

    return {"message": f"{req.quantity} {ship_type} ships added to {req.fleet_name}"}
