from fastapi import APIRouter, HTTPException 
from app.db.database import db 
from app.core.schemas import ConversationResponse

router = APIRouter()

@router.post("/conversations", response_model=ConversationResponse)
def create_conversation():
    """Creates a new conversation session in the database."""
    
    try:
        response = db.table("conversations").insert({"summary": None}).execute()
        
        #return the first row
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


