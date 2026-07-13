from fastapi.testclient import TestClient

from src.app import app, activities


def test_duplicate_signup_is_rejected():
    original_participants = activities["Chess Club"]["participants"].copy()
    try:
        client = TestClient(app)

        response = client.post(
            "/activities/Chess%20Club/signup",
            params={"email": "michael@mergington.edu"},
        )

        assert response.status_code == 400
        assert "already signed up" in response.json()["detail"].lower()
        assert activities["Chess Club"]["participants"].count("michael@mergington.edu") == 1
    finally:
        activities["Chess Club"]["participants"] = original_participants
