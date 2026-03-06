from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), default="PEN")
    provider = Column(String(50), nullable=False)  # mercadopago, paypal, stripe
    status = Column(String(50), default="pending")  # pending, completed, failed, refunded
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    client = relationship("Client", back_populates="payments")
    business = relationship("Business", back_populates="payments")
