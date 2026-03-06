from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.payment import Payment
from app.schemas.payment import PaymentWebhook, PaymentResponse

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/webhook", response_model=PaymentResponse)
def payment_webhook(data: PaymentWebhook, db: Session = Depends(get_db)):
    payment = Payment(
        client_id=data.client_id,
        business_id=data.business_id,
        amount=data.amount,
        currency=data.currency,
        provider=data.provider,
        status=data.status,
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment
