from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.business import Business
from app.schemas.business import BusinessCreate, BusinessResponse

router = APIRouter(prefix="/businesses", tags=["businesses"])


@router.post("/", response_model=BusinessResponse)
def create_business(data: BusinessCreate, db: Session = Depends(get_db)):
    business = Business(name=data.name, type=data.type)
    db.add(business)
    db.commit()
    db.refresh(business)
    return business


@router.get("/", response_model=List[BusinessResponse])
def list_businesses(db: Session = Depends(get_db)):
    return db.query(Business).all()
