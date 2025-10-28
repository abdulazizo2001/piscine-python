from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import os

from dock_repositories import SpaceDockFileRepository, SpaceDockInMemoryRepository
from dock import SpaceDock
from space_yard import SpaceYard
from exceptions import ResourceError
from spaceships_lib import Interceptor, Bomber, Cruiser, Frigate, Destroyer

app = FastAPI()

# ===============================
# Initialisation du dépôt
# ===============================
def init_dock_repository():
    repo_type = os.getenv("DOCK_REPOSITORY", "file").lower()
    if repo_type == "file":
        return SpaceDockFileRepository("fleets.pickle")
    elif repo_type == "in_memory":
        return SpaceDockInMemoryRepository()
    else:
        raise ValueError(f"Repository {repo_type} does not exist")

REPO = init_dock_repository()

# ===============================
# Modèle de requête POST /ship
# ===============================
class BuildShipsRequest(BaseModel):
    metal_stock: int
    crystal_stock: int
    fleet_name: str
    quantity: int
    ship_name: str

# ===============================
# Fonction utilitaire pour récupérer la classe de navire
# ===============================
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

# ===============================
# Route GET /ship/fleet/{fleet_name}
# ===============================
@app.get("/ship/fleet/{fleet_name}", status_code=status.HTTP_200_OK)
def get_fleet_report(fleet_name: str):
    dock: SpaceDock = REPO.load()
    fleet = dock[fleet_name]  # crée si n'existe pas
    return fleet.get_report()

# ===============================
# Route POST /ship
# ===============================
@app.post("/ship", status_code=status.HTTP_201_CREATED)
def build_ships(req: BuildShipsRequest):
    dock: SpaceDock = REPO.load()

    # Récupérer la classe du navire
    try:
        ship_cls = get_ship_class_by_name(req.ship_name)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown ship type: {req.ship_name}",
        )

    yard = SpaceYard(dock)

    # Construire les navires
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

    # Sauvegarder uniquement si tout a réussi
    REPO.save(dock)
    return None
