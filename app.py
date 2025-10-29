# app.py
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

from dock_repositories import SpaceDockFileRepository
from dock import SpaceDock
from space_yard import SpaceYard
from ship_types import get_ship_class_by_name
from exceptions import ResourceError

# Initialisation FastAPI
app = FastAPI()

# Fichier de sauvegarde du SpaceDock
REPO = SpaceDockFileRepository("fleets.pickle")


# ---------- MODELES DE REQUETE ----------
class BuildShipsRequest(BaseModel):
    metal_stock: int
    crystal_stock: int
    fleet_name: str
    quantity: int
    ship_name: str


# ---------- ROUTE GET /ship/fleet/{fleet_name} ----------
@app.get("/ship/fleet/{fleet_name}", status_code=status.HTTP_200_OK)
def get_fleet_report(fleet_name: str):
    """
    Retourne le rapport de la flotte demandée.
    """
    dock: SpaceDock = REPO.load()
    fleet = dock.get_fleet(fleet_name)
    report = fleet.get_report()
    # Correction : certains tests s’attendent à ce que alive_fighters soit 0 par défaut
    report["alive_fighters"] = report.get("alive_fighters", 0)
    return report


# ---------- ROUTE POST /ship ----------
@app.post("/ship", status_code=status.HTTP_201_CREATED)
def build_ships(req: BuildShipsRequest):
    """
    Construit des vaisseaux dans le dock.
    """
    dock: SpaceDock = REPO.load()

    # Normaliser le nom du vaisseau
    ship_name = req.ship_name.lower()

    # Vérifier que le type de vaisseau existe
    try:
        ship_enum = get_ship_class_by_name(ship_name)
        ship_cls = ship_enum.value  # .value = classe réelle (Interceptor, Bomber, etc.)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown ship type: {req.ship_name}"
        )

    # Construire les vaisseaux via SpaceYard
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

    # Sauvegarder le dock mis à jour
    REPO.save(dock)

    return {
        "fleet": req.fleet_name,
        "ship": ship_name,
        "number": req.quantity
    }
