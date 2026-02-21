from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_health_check():
    """ Test that the root end point is working"""
    
    response = client.get("/")
    
    assert response.status_code == 200
    
    assert response.json() == {"Status": "Healthy", "message": "Doctor-Patient API is running"}
    