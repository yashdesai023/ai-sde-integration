from fastapi.testclient import TestClient
from main import app  # Import the app from main.py

client = TestClient(app)

def test_home_route():
    """Test the root/home endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "Titanic ML Model API" in response.json()["message"]

def test_predict_valid_data_female_survives():
    """Test prediction for a passenger who should survive."""
    payload = {
        "Pclass": 1,
        "Sex": "female",
        "Age": 25,
        "Fare": 80.5
        # Removed "Embarked": "C" as it's not in the Pydantic model
    }
    response = client.post("/predict", json=payload)
    data = response.json()
    
    assert response.status_code == 200
    assert "Survived" in data  # Changed from "survived" to "Survived"
    assert isinstance(data["Survived"], bool)
    assert data["Survived"] is True # Based on typical Titanic data, this passenger should survive
    assert "Probability" in data
    assert isinstance(data["Probability"], float)

def test_predict_valid_data_male_does_not_survive():
    """Test prediction for a passenger who should not survive."""
    payload = {
        "Pclass": 3,
        "Sex": "male",
        "Age": 35,
        "Fare": 7.0
    }
    response = client.post("/predict", json=payload)
    data = response.json()
    
    assert response.status_code == 200
    assert "Survived" in data
    assert data["Survived"] is False # This passenger should not survive
    assert "Probability" in data

def test_predict_invalid_data_types():
    """Test for data that doesn't match the Pydantic model's types."""
    payload = {
        "Pclass": "Third",  # Invalid type (should be int)
        "Sex": "male",
        "Age": "Twenty",   # Invalid type (should be float)
        "Fare": 50.0
    }
    response = client.post("/predict", json=payload)
    # FastAPI returns 422 Unprocessable Entity for Pydantic validation errors
    assert response.status_code == 422
    assert "detail" in response.json()

def test_predict_missing_data():
    """Test for a payload that is missing required fields."""
    payload = {
        "Pclass": 1,
        "Sex": "female"
        # Missing Age and Fare
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
    assert "detail" in response.json()
