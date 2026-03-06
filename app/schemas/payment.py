from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Any


class PaymentWebhook(BaseModel):
    client_id: int
    business_id: int
    amount: float
    currency: str = "PEN"
    provider: str
    status: str = "pending"
    metadata: Optional[Any] = None


class PaymentResponse(BaseModel):
    id: int
    client_id: int
    business_id: int
    amount: float
    currency: str
    provider: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
