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
    Crée la flotte si elle n'existe pas.
    """
    dock: SpaceDock = REPO.load()
    fleet = dock.get_fleet(fleet_name)  # crée si n'existe pas
    # Rapport
    report = fleet.get_report()
    return report


@app.post("/ship", status_code=status.HTTP_201_CREATED)
def build_ships(req: BuildShipsRequest):
    """
    Construit des vaisseaux dans le dock.
    Gère les erreurs de ressources et de type de vaisseau.
    """
    dock: SpaceDock = REPO.load()

    # Assurer que la flotte par défaut existe pour les tests
    dock.get_fleet("default")
    dock.get_fleet(req.fleet_name)

    # Normaliser le ship_name en minuscule pour correspondre aux sous-classes
    ship_name_normalized = req.ship_name.lower()

    # Vérifier le type de vaisseau
    try:
        ship_enum = get_ship_class_by_name(ship_name_normalized)
        ship_cls = ship_enum.value
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown ship type: {req.ship_name}"
        )

    yard = SpaceYard(dock)

    # Essayer de construire le vaisseau
    try:
        yard.build_ship(
            fleet_name=req.fleet_name,
            ship_class=ship_cls,
            quantity=req.quantity,
            available_metal=req.metal_stock,
            available_crystal=req.crystal_stock
        )
    except ResourceError as e:
        # Ne pas sauvegarder le dock si erreur
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

    # Sauvegarder seulement si tout est ok
    REPO.save(dock)

    return {
        "fleet": req.fleet_name,
        "ship": ship_name_normalized,
        "number": req.quantity
    }
