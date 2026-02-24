from fastapi import APIRouter, WebSocket, WebSocketDisconnect 
from typing import List
import json
from app.services.ai_service import translate_medical_text
from app.db.database import db

ws_router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)
            

manager = ConnectionManager()

@ws_router.websocket("/ws/{conversation_id}/{role}")
async def chat_endpoint(websocket: WebSocket, conversation_id: str, role: str):
    
    await manager.connect(websocket)
    
    try:
        while True:
            original_text =  await websocket.receive_text()
            
            translated_text = await translate_medical_text(original_text, role)
            
            db.table("messages").insert({
                "conversation_id": conversation_id,
                "sender_role": role,
                "original_text": original_text,
                "translated_text": translated_text
            }).execute() 
            
            payload = {
                "sender_role": role,
                "original_text": original_text,
                "translated_text": translated_text
            } 
            
            await manager.broadcast(json.dumps(payload))
    except:
        manager.disconnect(websocket)
        await manager.broadcast(f"System: {role.capitalize()} has left the chat.")        
        
        