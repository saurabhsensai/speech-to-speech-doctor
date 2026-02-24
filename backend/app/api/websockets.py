from fastapi import APIRouter, WebSocket, WebSocketDisconnect 
from typing import List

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
            data = await websocket.receive_text()
            
            #to do 
            
            await manager.broadcast(f"{role.capitalize()}: {data}")
    except:
        manager.disconnect(websocket)
        await manager.broadcast(f"System: {role.capitalize()} has left the chat.")        
        
        