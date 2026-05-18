from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from app.database import SessionLocal
from app import models
from app.services.job_scraper import JobScraperService
import asyncio

router = APIRouter()


class JobCreate(BaseModel):
    title: str
    company: str
    location: Optional[str] = None
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    job_description: str
    job_url: str
    source: str
    required_skills: Optional[List[str]] = []


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/search")
async def search_jobs(
    query: str = Query(...),
    source: str = "linkedin",
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Search for jobs across platforms."""
    try:
        scraper = JobScraperService()

        jobs = []
        if source == "linkedin":
            jobs = await scraper.scrape_linkedin_jobs(query, limit)
        elif source == "naukri":
            jobs = await scraper.scrape_naukri_jobs(query, limit)
        elif source == "indeed":
            jobs = await scraper.scrape_indeed_jobs(query, limit)

        # Save jobs to database
        saved_jobs = []
        for job_data in jobs:
            job = models.Job(
                title=job_data.get("title"),
                company=job_data.get("company"),
                location=job_data.get("location"),
                job_description=job_data.get("description", ""),
                job_url=job_data.get("url"),
                source=models.JobSourceEnum(job_data.get("source", "linkedin")),
                required_skills=job_data.get("skills", [])
            )
            db.add(job)
            saved_jobs.append(job)

        db.commit()

        return {
            "source": source,
            "query": query,
            "count": len(saved_jobs),
            "jobs": [
                {
                    "id": j.id,
                    "title": j.title,
                    "company": j.company,
                    "location": j.location,
                    "job_url": j.job_url
                }
                for j in saved_jobs
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
async def list_jobs(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """List all jobs."""
    jobs = db.query(models.Job).offset(skip).limit(limit).all()
    total = db.query(models.Job).count()

    return {
        "total": total,
        "jobs": [
            {
                "id": j.id,
                "title": j.title,
                "company": j.company,
                "location": j.location,
                "salary_min": j.salary_min,
                "salary_max": j.salary_max,
                "remote": j.remote,
                "source": j.source.value
            }
            for j in jobs
        ]
    }


@router.get("/{job_id}")
async def get_job(job_id: int, db: Session = Depends(get_db)):
    """Get job details."""
    job = db.query(models.Job).filter(models.Job.id == job_id).first()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "id": job.id,
        "title": job.title,
        "company": job.company,
        "location": job.location,
        "salary_min": job.salary_min,
        "salary_max": job.salary_max,
        "job_description": job.job_description,
        "job_url": job.job_url,
        "required_skills": job.required_skills,
        "remote": job.remote
    }


@router.post("/")
async def create_job(job_data: JobCreate, db: Session = Depends(get_db)):
    """Create a new job."""
    try:
        job = models.Job(**job_data.dict())
        db.add(job)
        db.commit()
        db.refresh(job)

        return {"id": job.id, "message": "Job created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
