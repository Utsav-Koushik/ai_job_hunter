from sqlalchemy.orm import Session
from sqlalchemy import func
from app.analytics.models import JobSearchStats
from app.jobs.models import Job, JobApplication
from app.applications.models import ApplicationTracker

class AnalyticsService:
    @staticmethod
    def get_or_create_stats(db: Session, user_id: int) -> JobSearchStats:
        stats = db.query(JobSearchStats).filter(JobSearchStats.user_id == user_id).first()
        if not stats:
            stats = JobSearchStats(user_id=user_id)
            db.add(stats)
            db.commit()
        return stats
    
    @staticmethod
    def update_stats(db: Session, user_id: int) -> JobSearchStats:
        stats = AnalyticsService.get_or_create_stats(db, user_id)
        stats.total_jobs_saved = db.query(func.count(Job.id)).filter(Job.user_id == user_id).scalar() or 0
        stats.total_applications = db.query(func.count(JobApplication.id)).filter(JobApplication.user_id == user_id).scalar() or 0
        stats.interviews_scheduled = db.query(func.count(ApplicationTracker.id)).filter(ApplicationTracker.user_id == user_id, ApplicationTracker.status == "interview_scheduled").scalar() or 0
        avg_score = db.query(func.avg(Job.match_score)).filter(Job.user_id == user_id).scalar()
        stats.avg_match_score = avg_score
        db.commit()
        db.refresh(stats)
        return stats
