from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class BusinessCreate(BaseModel):
    name: str
    type: str


class BusinessResponse(BaseModel):
    id: int
    name: str
    type: str
    created_at: datetime

    class Config:
        from_attributes = True
