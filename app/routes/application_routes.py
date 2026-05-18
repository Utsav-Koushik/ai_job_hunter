from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.database import SessionLocal
from app import models
from datetime import datetime

router = APIRouter()


class ApplicationCreate(BaseModel):
    user_id: int
    job_id: int
    resume_version_id: Optional[int] = None


class ApplicationUpdate(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None
    interview_scheduled: Optional[bool] = None
    interview_date: Optional[datetime] = None


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
async def create_application(app_data: ApplicationCreate, db: Session = Depends(get_db)):
    """Create a new application."""
    try:
        application = models.Application(
            user_id=app_data.user_id,
            job_id=app_data.job_id,
            resume_version_id=app_data.resume_version_id,
            status=models.ApplicationStatusEnum.SAVED,
            applied_at=datetime.utcnow()
        )
        db.add(application)
        db.commit()
        db.refresh(application)

        return {
            "id": application.id,
            "status": application.status.value,
            "message": "Application created successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
async def list_applications(
    user_id: int,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """List applications for a user."""
    query = db.query(models.Application).filter(models.Application.user_id == user_id)

    if status:
        query = query.filter(models.Application.status == status)

    total = query.count()
    applications = query.offset(skip).limit(limit).all()

    return {
        "total": total,
        "applications": [
            {
                "id": app.id,
                "job_id": app.job_id,
                "status": app.status.value,
                "ats_score": app.ats_score,
                "applied_at": app.applied_at,
                "response_received": app.response_received
            }
            for app in applications
        ]
    }


@router.get("/{application_id}")
async def get_application(application_id: int, db: Session = Depends(get_db)):
    """Get application details."""
    application = db.query(models.Application).filter(models.Application.id == application_id).first()

    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    return {
        "id": application.id,
        "user_id": application.user_id,
        "job_id": application.job_id,
        "status": application.status.value,
        "ats_score": application.ats_score,
        "notes": application.notes,
        "applied_at": application.applied_at,
        "response_received": application.response_received,
        "interview_scheduled": application.interview_scheduled
    }


@router.patch("/{application_id}")
async def update_application(
    application_id: int,
    app_update: ApplicationUpdate,
    db: Session = Depends(get_db)
):
    """Update application status."""
    application = db.query(models.Application).filter(models.Application.id == application_id).first()

    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    if app_update.status:
        application.status = models.ApplicationStatusEnum(app_update.status)
    if app_update.notes:
        application.notes = app_update.notes
    if app_update.interview_scheduled is not None:
        application.interview_scheduled = app_update.interview_scheduled
    if app_update.interview_date:
        application.interview_date = app_update.interview_date

    application.last_updated_at = datetime.utcnow()
    db.commit()
    db.refresh(application)

    return {
        "id": application.id,
        "status": application.status.value,
        "message": "Application updated successfully"
    }
