from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models
from app.services.analytics_service import AnalyticsService, SkillGapService

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/dashboard/{user_id}")
async def get_dashboard(user_id: int, db: Session = Depends(get_db)):
    """Get analytics dashboard for user."""
    try:
        summary = AnalyticsService.get_dashboard_summary(user_id, db)
        return summary
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/applications/{user_id}")
async def get_application_stats(user_id: int, db: Session = Depends(get_db)):
    """Get application statistics."""
    try:
        stats = AnalyticsService.get_application_stats(user_id, db)
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/ats/{user_id}")
async def get_ats_analytics(user_id: int, db: Session = Depends(get_db)):
    """Get ATS score analytics."""
    try:
        analytics = AnalyticsService.get_ats_analytics(user_id, db)
        return analytics
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/response-rate/{user_id}")
async def get_response_rate(user_id: int, db: Session = Depends(get_db)):
    """Get response rate analytics."""
    try:
        rate = AnalyticsService.get_response_rate(user_id, db)
        return rate
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/skill-gap")
async def analyze_skill_gap(
    user_id: int,
    resume_id: int,
    db: Session = Depends(get_db)
):
    """Analyze skill gaps for user."""
    try:
        resume = db.query(models.Resume).filter(models.Resume.id == resume_id).first()

        if not resume:
            raise HTTPException(status_code=404, detail="Resume not found")

        # Get recent job descriptions
        recent_jobs = db.query(models.Job).limit(50).all()
        job_descriptions = [job.job_description for job in recent_jobs]

        # Analyze gaps
        gaps = SkillGapService.analyze_skill_gaps(
            resume.original_text,
            job_descriptions,
            db,
            user_id
        )

        return gaps
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
