from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MemoCreate(BaseModel):
    content: str

class MemoResponse(BaseModel):
    id: int
    content: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class MemoDelete(BaseModel):
    id: int