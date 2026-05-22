from src.app import activities


def test_unregister_success_removes_participant(client):
    email = activities["Chess Club"]["participants"][0]

    response = client.delete(f"/activities/Chess Club/signup?email={email}")

    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from Chess Club"
    assert email not in activities["Chess Club"]["participants"]


def test_unregister_activity_not_found_returns_404(client):
    response = client.delete("/activities/Unknown Activity/signup?email=test@mergington.edu")

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_participant_not_found_returns_404(client):
    response = client.delete("/activities/Chess Club/signup?email=ghost@mergington.edu")

    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found in this activity"
