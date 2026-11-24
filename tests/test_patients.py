from fastapi.testclient import TestClient
from fastapi import status
from main import app as patient_app

patient_client = TestClient(patient_app)

def test_patient_root():
    response = patient_client.get("/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["message"] == "Hello, World!"

def test_patient_view_data():
    response = patient_client.get("/view_data")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    if len(data) > 0:
        assert "id" in data[0]
        assert "name" in data[0]

def test_patient_not_found():
    response = patient_client.get("/patients/NONEXISTENT_ID_9999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
