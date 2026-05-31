from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import Complaint
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class ComplaintCreate(BaseModel):
    user_id: int
    title: str
    description: str
    category: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None

@router.post("/")
def create_complaint(complaint: ComplaintCreate, db: Session = Depends(get_db)):
    new_complaint = Complaint(
        user_id=complaint.user_id,
        title=complaint.title,
        description=complaint.description,
        category=complaint.category,
        latitude=complaint.latitude,
        longitude=complaint.longitude
    )
    db.add(new_complaint)
    db.commit()
    db.refresh(new_complaint)
    return {"message": "Complaint created", "id": new_complaint.id}

@router.get("/")
def get_complaints(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    complaints = db.query(Complaint).offset(skip).limit(limit).all()
    return [{"id": c.id, "title": c.title, "status": c.status} for c in complaints]

@router.get("/{id}")
def get_complaint(id: int, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.id == id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return {"id": complaint.id, "title": complaint.title, "description": complaint.description, "status": complaint.status}

@router.put("/{id}/status")
def update_complaint_status(id: int, status: str, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.id == id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    complaint.status = status
    db.commit()
    db.refresh(complaint)
    return {"id": complaint.id, "status": complaint.status}
