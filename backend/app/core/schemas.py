from pydantic import BaseModel
from typing import Optional
from datetime import datetime 

class ConversationResponse(BaseModel):
    id: str
    created_at: datetime
    summary: Optional[str] = None 
    
    class Config:
        from_attributes = True