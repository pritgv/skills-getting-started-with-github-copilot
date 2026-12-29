from fastapi.testclient import TestClient

from src.app import app, activities


client = TestClient(app)


def test_signup_participant_refreshes_activity_data():
    activity = activities["Chess Club"]
    original_participants = activity["participants"].copy()
    email = "test-signup@mergington.edu"

    try:
        response = client.post(
            "/activities/Chess%20Club/signup",
            params={"email": email},
        )

        assert response.status_code == 200
        assert email in activity["participants"]
        assert client.get("/activities").json()["Chess Club"]["participants"][-1] == email
    finally:
        activity["participants"] = original_participants


def test_unregister_participant():
    activity = activities["Chess Club"]
    original_participants = activity["participants"].copy()
    email = "test-delete@mergington.edu"
    activity["participants"].append(email)

    try:
        response = client.delete(
            f"/activities/Chess%20Club/participants/{email}"
        )

        assert response.status_code == 200
        assert email not in activity["participants"]
    finally:
        activity["participants"] = original_participants


def test_unregister_unknown_participant():
    response = client.delete(
        "/activities/Chess%20Club/participants/not-signed-up@mergington.edu"
    )

    assert response.status_code == 404
