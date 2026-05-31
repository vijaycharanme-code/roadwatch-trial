from fastapi import FastAPI

from app.routers import users, complaints, projects, health
from app.models import models
from app.core.database import engine

# Create tables if they don't exist
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="RoadWatch Backend API")

app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(complaints.router, prefix="/api/complaints", tags=["complaints"])
app.include_router(projects.router, prefix="/api/projects", tags=["projects"])
app.include_router(health.router, prefix="/api/health", tags=["health"])

@app.get("/")
def read_root():
    return {"message": "Welcome to RoadWatch API"}
