from sqlalchemy.orm import Session
from app.jobs.models import Job, JobApplication
from app.utils.errors import NotFoundError, ForbiddenError
from app.utils.validators import validate_job_title

class JobService:
    @staticmethod
    def create_job(db: Session, user_id: int, title: str, company: str, location: str, job_url: str = None, description: str = None, salary_min: float = None, salary_max: float = None, source: str = "manual") -> Job:
        validate_job_title(title)
        job = Job(user_id=user_id, title=title, company=company, location=location, job_url=job_url, description=description, salary_min=salary_min, salary_max=salary_max, source=source, status="saved")
        db.add(job)
        db.commit()
        db.refresh(job)
        return job
    
    @staticmethod
    def get_job(db: Session, job_id: int) -> Job:
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise NotFoundError("Job not found")
        return job
    
    @staticmethod
    def get_user_jobs(db: Session, user_id: int, skip: int = 0, limit: int = 20) -> list:
        return db.query(Job).filter(Job.user_id == user_id).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_job_status(db: Session, job_id: int, user_id: int, status: str) -> Job:
        job = JobService.get_job(db, job_id)
        if job.user_id and job.user_id != user_id:
            raise ForbiddenError()
        job.status = status
        db.commit()
        db.refresh(job)
        return job
    
    @staticmethod
    def apply_to_job(db: Session, user_id: int, job_id: int, cover_letter: str = None) -> JobApplication:
        job = JobService.get_job(db, job_id)
        existing = db.query(JobApplication).filter(JobApplication.user_id == user_id, JobApplication.job_id == job_id).first()
        if existing:
            raise ValueError("Already applied to this job")
        app = JobApplication(user_id=user_id, job_id=job_id, cover_letter=cover_letter, status="applied")
        db.add(app)
        db.commit()
        db.refresh(app)
        return app
    
    @staticmethod
    def get_applications(db: Session, user_id: int) -> list:
        return db.query(JobApplication).filter(JobApplication.user_id == user_id).all()
