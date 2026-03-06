from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ClientCreate(BaseModel):
    business_id: int
    lead_id: Optional[int] = None
    name: str
    email: Optional[str] = None


class ClientResponse(BaseModel):
    id: int
    business_id: int
    lead_id: Optional[int]
    name: str
    email: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
