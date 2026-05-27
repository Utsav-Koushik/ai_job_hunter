from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from app.jobs.schemas import JobCreate, JobResponse, ApplicationCreate, ApplicationResponse
from app.jobs.service import JobService
from app.database import get_db
from app.middleware.auth import get_current_user
from app.auth.service import AuthService

router = APIRouter(prefix="/jobs", tags=["jobs"])

@router.post("/search")
async def search_jobs(
    query: str = Query(...),
    source: str = "linkedin",
    limit: int = 10,
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Mock/Scrape jobs (authenticating client first)
    return {
        "source": source,
        "query": query,
        "count": limit,
        "jobs": [
            {
                "id": i + 1,
                "title": f"{query} - Job {i + 1}",
                "company": f"Company {i + 1}",
                "location": "Remote",
                "job_url": f"https://{source}.com/jobs/{i + 1}"
            }
            for i in range(limit)
        ]
    }

@router.post("", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
async def create_job(job_data: JobCreate, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    job = JobService.create_job(db, user.id, job_data.title, job_data.company, job_data.location, job_data.job_url, job_data.description, job_data.salary_min, job_data.salary_max, job_data.source)
    return JobResponse.from_orm(job)

@router.get("", response_model=list[JobResponse])
async def get_jobs(skip: int = 0, limit: int = 20, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    jobs = JobService.get_user_jobs(db, user.id, skip, limit)
    return [JobResponse.from_orm(job) for job in jobs]

@router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: int, db: Session = Depends(get_db)):
    job = JobService.get_job(db, job_id)
    return JobResponse.from_orm(job)

@router.post("/{job_id}/apply", response_model=ApplicationResponse)
async def apply_job(job_id: int, app_data: ApplicationCreate, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    application = JobService.apply_to_job(db, user.id, job_id, app_data.cover_letter)
    return ApplicationResponse.from_orm(application)

@router.get("/applications/all", response_model=list[ApplicationResponse])
async def get_applications(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    apps = JobService.get_applications(db, user.id)
    return [ApplicationResponse.from_orm(app) for app in apps]
