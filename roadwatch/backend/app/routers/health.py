from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import RoadHealth

router = APIRouter()

@router.get("/")
def get_road_health(db: Session = Depends(get_db)):
    health_records = db.query(RoadHealth).all()
    if not health_records:
        return {"overall_health_score": 85, "message": "No specific segment data found, returning default."}

    avg_score = sum(record.health_score for record in health_records if record.health_score) / len(health_records)
    return {"overall_health_score": avg_score, "segments_evaluated": len(health_records)}
