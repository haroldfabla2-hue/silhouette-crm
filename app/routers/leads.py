from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.lead import Lead
from app.schemas.lead import LeadCreate, LeadResponse, LeadStatusUpdate

router = APIRouter(prefix="/leads", tags=["leads"])


@router.post("/", response_model=LeadResponse)
def create_lead(data: LeadCreate, db: Session = Depends(get_db)):
    lead = Lead(**data.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


@router.get("/", response_model=List[LeadResponse])
def list_leads(business_id: int = None, db: Session = Depends(get_db)):
    query = db.query(Lead)
    if business_id:
        query = query.filter(Lead.business_id == business_id)
    return query.all()


@router.put("/{lead_id}/status", response_model=LeadResponse)
def update_lead_status(lead_id: int, data: LeadStatusUpdate, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    lead.status = data.status
    db.commit()
    db.refresh(lead)
    return lead
