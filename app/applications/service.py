from sqlalchemy.orm import Session
from app.applications.models import ApplicationTracker
from app.utils.errors import NotFoundError

class ApplicationService:
    @staticmethod
    def create_tracker(db: Session, user_id: int, job_id: int) -> ApplicationTracker:
        existing = db.query(ApplicationTracker).filter(ApplicationTracker.user_id == user_id, ApplicationTracker.job_id == job_id).first()
        if existing:
            return existing
        tracker = ApplicationTracker(user_id=user_id, job_id=job_id, status="applied")
        db.add(tracker)
        db.commit()
        db.refresh(tracker)
        return tracker
    
    @staticmethod
    def update_interview(db: Session, tracker_id: int, user_id: int, interview_date, interview_type: str, notes: str = None) -> ApplicationTracker:
        tracker = db.query(ApplicationTracker).filter(ApplicationTracker.id == tracker_id, ApplicationTracker.user_id == user_id).first()
        if not tracker:
            raise NotFoundError("Tracker not found")
        tracker.interview_date = interview_date
        tracker.interview_type = interview_type
        tracker.notes = notes
        tracker.status = "interview_scheduled"
        db.commit()
        db.refresh(tracker)
        return tracker
    
    @staticmethod
    def get_user_trackers(db: Session, user_id: int) -> list:
        return db.query(ApplicationTracker).filter(ApplicationTracker.user_id == user_id).all()
