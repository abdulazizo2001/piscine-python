from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import os

from dock_repositories import SpaceDockFileRepository, SpaceDockInMemoryRepository
from dock import SpaceDock
from space_yard import SpaceYard
from ship_types import get_ship_class_by_name
from exceptions import ResourceError

app = FastAPI()

# Initialisation du dépôt
def init_dock_repository():
    repo_type = os.getenv("DOCK_REPOSITORY", "file").lower()
    if repo_type == "file":
        return SpaceDockFileRepository("fleets.pickle")
    elif repo_type == "in_memory":
        return SpaceDockInMemoryRepository()
    else:
        raise ValueError(f"Repository {repo_type} does not exist")

REPO = init_dock_repository()

# Modèle de requête pour la construction de navires
class BuildShipsRequest(BaseModel):
    metal_stock: int
    crystal_stock: int
    fleet_name: str
    quantity: int
    ship_name: str

# Route GET pour récupérer la flotte
@app.get("/ship/fleet/{fleet_name}", status_code=status.HTTP_200_OK)
def get_fleet_report(fleet_name: str):
    dock: SpaceDock = REPO.load()
    fleet = dock[fleet_name]  # crée si n'existe pas
    return fleet.get_report()

# Route POST pour construire des navires
@app.post("/ship", status_code=status.HTTP_201_CREATED)
def build_ships(req: BuildShipsRequest):
    dock: SpaceDock = REPO.load()

    try:
        ship_enum = get_ship_class_by_name(req.ship_name)
        ship_cls = ship_enum.value
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown ship type: {req.ship_name}",
        )

    yard = SpaceYard(dock)
    try:
        yard.build_ship(
            fleet_name=req.fleet_name,
            ship_class=ship_cls,
            quantity=req.quantity,
            available_metal=req.metal_stock,
            available_crystal=req.crystal_stock,
        )
    except ResourceError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

    REPO.save(dock)
    return None
