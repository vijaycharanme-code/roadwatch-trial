from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import Project
from pydantic import BaseModel

router = APIRouter()

class ProjectCreate(BaseModel):
    project_name: str
    road_name: str
    budget_allocated: float

@router.post("/")
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    new_project = Project(
        project_name=project.project_name,
        road_name=project.road_name,
        budget_allocated=project.budget_allocated
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return {"message": "Project created", "id": new_project.id}

@router.get("/")
def get_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    projects = db.query(Project).offset(skip).limit(limit).all()
    return [{"id": p.id, "project_name": p.project_name, "progress": p.progress_percentage} for p in projects]
