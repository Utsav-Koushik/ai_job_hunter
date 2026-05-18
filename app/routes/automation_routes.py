from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import SessionLocal
from app import models
from app.services.job_scraper import AutomationService
from datetime import datetime

router = APIRouter()


class AutoApplyRequest(BaseModel):
    user_id: int
    job_id: int
    resume_version_id: int


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/apply")
async def auto_apply(request: AutoApplyRequest, db: Session = Depends(get_db)):
    """Attempt to auto-apply to a job."""
    try:
        job = db.query(models.Job).filter(models.Job.id == request.job_id).first()
        resume = db.query(models.Resume).filter(models.Resume.id == request.resume_version_id).first()

        if not job or not resume:
            raise HTTPException(status_code=404, detail="Job or resume not found")

        automation = AutomationService()
        await automation.initialize_browser()

        result = await automation.auto_apply_to_job(job.job_url, resume.file_path)

        log = models.AutomationLog(
            user_id=request.user_id,
            job_id=request.job_id,
            action="apply",
            status=result.get("status", "pending"),
            error_message=result.get("message"),
            log_details=result
        )
        db.add(log)

        app = db.query(models.Application).filter(
            models.Application.user_id == request.user_id,
            models.Application.job_id == request.job_id
        ).first()

        if not app:
            app = models.Application(
                user_id=request.user_id,
                job_id=request.job_id,
                resume_version_id=request.resume_version_id
            )
            db.add(app)

        app.status = models.ApplicationStatusEnum.APPLIED
        app.applied_at = datetime.utcnow()
        app.auto_applied = True
        app.automation_log_id = log.id

        db.commit()

        await automation.close_browser()

        return {
            "job_id": request.job_id,
            "status": result.get("status"),
            "message": result.get("message"),
            "application_id": app.id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/bulk-apply")
async def bulk_apply(user_id: int, job_ids: list, resume_version_id: int, db: Session = Depends(get_db)):
    """Bulk apply to multiple jobs."""
    results = []

    for job_id in job_ids:
        try:
            job = db.query(models.Job).filter(models.Job.id == job_id).first()
            if job:
                app = models.Application(
                    user_id=user_id,
                    job_id=job_id,
                    resume_version_id=resume_version_id,
                    status=models.ApplicationStatusEnum.APPLIED,
                    applied_at=datetime.utcnow(),
                    auto_applied=True
                )
                db.add(app)
                results.append({"job_id": job_id, "status": "applied"})
        except Exception as e:
            results.append({"job_id": job_id, "status": "failed", "error": str(e)})

    db.commit()

    return {
        "total_jobs": len(job_ids),
        "results": results,
        "message": "Bulk apply completed"
    }


@router.get("/logs/{user_id}")
async def get_automation_logs(user_id: int, skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """Get automation logs for a user."""
    logs = db.query(models.AutomationLog).filter(
        models.AutomationLog.user_id == user_id
    ).offset(skip).limit(limit).all()

    total = db.query(models.AutomationLog).filter(models.AutomationLog.user_id == user_id).count()

    return {
        "total": total,
        "logs": [
            {
                "id": log.id,
                "action": log.action,
                "status": log.status,
                "created_at": log.created_at,
                "error": log.error_message
            }
            for log in logs
        ]
    }
