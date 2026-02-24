from fastapi.testclient import TestClient
from app.main import app
from app.db.database import get_db
from unittest.mock import patch
import json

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
        
        
@patch('app.api.websockets.translate_medical_text')
def test_websocket_chat(mock_translate):
     mock_translate.return_value = "Hola desde el doctor!"
     
     conv_response = client.post("/api/conversations")
     conversation_id = conv_response.json()["id"]
     
     with client.websocket_connect(f"/api/ws/{conversation_id}/doctor") as websocket:
         websocket.send_text("Hello from the doctor!")
         data = websocket.receive_text()
         
         payload = json.loads(data)
         
         assert payload["sender_role"] == "doctor"
         assert payload["original_text"] == "Hello from the doctor!"
         assert payload["translated_text"] == "Hola desde el doctor!"
         
         mock_translate.assert_called_once()