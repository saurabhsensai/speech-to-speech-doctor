from fastapi.testclient import TestClient
from app.main import app
from app.db.database import get_db

client = TestClient(app)

def test_health_check():
    """ Test that the root end point is working"""
    
    response = client.get("/")
    
    assert response.status_code == 200
    
    assert response.json() == {"Status": "Healthy", "message": "Doctor-Patient API is running"}
   
def test_supabase_connection():
    try:
        client = get_db()
        assert client is not None
    except:
        assert False, "Failed to load Supabase credentials"
 