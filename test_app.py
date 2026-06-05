from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_get_default_fleet():
    response = client.get("/ship/fleet/default")
    assert response.status_code == 200
    assert "alive_fighters" in response.json()
