from src.app import activities


def test_signup_success_adds_participant(client):
    email = "newstudent@mergington.edu"
    response = client.post(f"/activities/Chess Club/signup?email={email}")

    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {email} for Chess Club"
    assert email in activities["Chess Club"]["participants"]


def test_signup_activity_not_found_returns_404(client):
    response = client.post("/activities/Unknown Activity/signup?email=test@mergington.edu")

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_duplicate_returns_400(client):
    existing_email = activities["Chess Club"]["participants"][0]
    response = client.post(f"/activities/Chess Club/signup?email={existing_email}")

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up"


def test_signup_full_activity_returns_400(client):
    activities["Full Club"] = {
        "description": "Always full",
        "schedule": "Daily",
        "max_participants": 1,
        "participants": ["full@mergington.edu"],
    }

    response = client.post("/activities/Full Club/signup?email=late@mergington.edu")

    assert response.status_code == 400
    assert response.json()["detail"] == "Activity is full"
