from fastapi import status

def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "message" in data
    # Verify process time middleware added the header
    assert "x-process-time" in response.headers

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["status"] == "Ok"
    assert data["model_loaded"] is True
    assert "version" in data

def test_placement_prediction_success(client):
    payload = {
        "college_name": "IIT Bombay",
        "cgpa": 9.2,
        "internships": 2,
        "projects": 4,
        "coding_score": 90.0,
        "communication_score": 85.0,
        "backlogs": 0,
        "github_username": "octocat"
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["college_detected_tier"] == "Tier 1"
    assert data["placement_status"] in ["Placed", "Not Placed"]
    assert "%" in data["placement_probability"]
    # Verify non-blocking external portfolio verification result is attached
    assert data["portfolio_details"] is not None
    assert data["portfolio_details"]["username"] == "octocat"
    assert data["portfolio_details"]["verified"] is True

def test_placement_validation_error(client):
    # Invalid CGPA (> 10)
    payload = {
        "college_name": "Unknown College",
        "cgpa": 12.5,
        "internships": 1,
        "projects": 1,
        "coding_score": 70.0,
        "communication_score": 70.0,
        "backlogs": 0
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

def test_external_portfolio_direct_endpoint(client):
    response = client.get("/verify-portfolio/octocat")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["username"] == "octocat"
    assert data["verified"] is True

def test_custom_exception_handling(client):
    response = client.get("/verify-portfolio/nonexistent_user_12345")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "ENTITY_NOT_FOUND"
    assert "GitHub user 'nonexistent_user_12345' not found" in data["message"]
