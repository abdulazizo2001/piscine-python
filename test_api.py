import requests

BASE_URL = "http://localhost:8000"

def test_build_and_query_fleet():
    # Nettoyer l'état initial
    import os
    if os.path.exists("fleets.pickle"):
        os.remove("fleets.pickle")

    # Construire des vaisseaux
    payload = {
        "metal_stock": 100000000,
        "crystal_stock": 1000000000,
        "fleet_name": "attackers",
        "quantity": 100,
        "ship_name": "interceptor"
    }
    response = requests.post(f"{BASE_URL}/ship", json=payload)
    assert response.status_code == 201

    # Interroger la flotte
    response = requests.get(f"{BASE_URL}/ship/fleet/attackers")
    assert response.status_code == 200
    data = response.json()

    # Vérifier les résultats
    assert data["alive_fighters"] == 100
    assert data["dead_fighters"] == 0
    assert data["alive_battleships"] == 0
    assert data["dead_battleships"] == 0
