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
 
def test_create_conversation():
    response = client.post("/api/conversations")
    
    assert response.status_code == 200
    
    data = response.json()
    assert "id" in data
    assert "created_at" in data
    assert "summary" in data
    assert data["summary"] is None
    
    
def test_websocket_chat():
    with client.websocket_connect("/api/ws/123/doctor") as websocket:
        websocket.send_text("Hello from the doctor!")
        
        data = websocket.receive_text()
        
        assert data == "Doctor: Hello from the doctor!"