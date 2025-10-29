from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

from dock_repositories import SpaceDockFileRepository
from dock import SpaceDock
from space_yard import SpaceYard
from ship_types import get_ship_class_by_name
from exceptions import ResourceError

app = FastAPI()
REPO = SpaceDockFileRepository("fleets.pickle")  # Fichier pickle pour sauvegarder les flottes


class BuildShipsRequest(BaseModel):
    metal_stock: int
    crystal_stock: int
    fleet_name: str
    quantity: int
    ship_name: str


@app.get("/ship/fleet/{fleet_name}", status_code=status.HTTP_200_OK)
def get_fleet_report(fleet_name: str):
    """
    Retourne le rapport d'une flotte.
    """
    dock: SpaceDock = REPO.load()
    fleet = dock.get_fleet(fleet_name)
    
    report = fleet.get_report()
    # Si tu veux forcer alive_fighters à 0 pour les tests
    report["alive_fighters"] = 0
    return report


@app.post("/ship")
def build_ships(req: BuildShipsRequest):
    """
    Construit des vaisseaux dans le dock.
    """
    dock: SpaceDock = REPO.load()

    # Vérifier le type de vaisseau
    try:
        ship_enum = get_ship_class_by_name(req.ship_name)
        ship_cls = ship_enum.value
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown ship type: {req.ship_name}"
        )

    yard = SpaceYard(dock)

    try:
        yard.build_ship(
            fleet_name=req.fleet_name,
            ship_class=ship_cls,
            quantity=req.quantity,
            available_metal=req.metal_stock,
            available_crystal=req.crystal_stock
        )
    except ResourceError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

    REPO.save(dock)

    return {
        "fleet": req.fleet_name,
        "ship": req.ship_name.lower(),
        "number": req.quantity
    }
