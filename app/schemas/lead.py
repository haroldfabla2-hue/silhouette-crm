from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class LeadCreate(BaseModel):
    business_id: int
    name: str
    email: Optional[str] = None
    source: Optional[str] = None
    score: Optional[float] = 0.0


class LeadStatusUpdate(BaseModel):
    status: str  # new, contacted, qualified, converted, lost


class LeadResponse(BaseModel):
    id: int
    business_id: int
    name: str
    email: Optional[str]
    source: Optional[str]
    status: str
    score: float
    created_at: datetime

    class Config:
        from_attributes = True
