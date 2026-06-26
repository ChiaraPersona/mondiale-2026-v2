from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db

init_db()
client = TestClient(app)


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_teams_page():
    response = client.get("/teams")
    assert response.status_code == 200


def test_team_detail_not_found():
    response = client.get("/teams/999")
    assert response.status_code == 404


def test_players_page():
    response = client.get("/players")
    assert response.status_code == 200


def test_player_detail_not_found():
    response = client.get("/players/999")
    assert response.status_code == 404


def test_matches_page():
    response = client.get("/matches")
    assert response.status_code == 200


def test_match_detail_not_found():
    response = client.get("/matches/999")
    assert response.status_code == 404


def test_prediction_page():
    response = client.get("/prediction")
    assert response.status_code == 200


def test_admin_page():
    response = client.get("/admin")
    assert response.status_code == 200
