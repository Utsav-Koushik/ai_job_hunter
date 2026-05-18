from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from app.database import SessionLocal
from app import models
from app.services.resume_parser import ResumeParser
from app.services.ai_service import generate_ats_resume
import os
from datetime import datetime

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    """Upload and parse resume."""
    try:
        # Save file
        upload_dir = "uploads/resumes"
        os.makedirs(upload_dir, exist_ok=True)
        file_path = os.path.join(upload_dir, f"{datetime.now().timestamp()}_{file.filename}")

        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Parse resume
        resume_text = ResumeParser.parse_resume(file_path)

        # Save to database
        resume = models.Resume(
            user_id=user_id,
            filename=file.filename,
            file_path=file_path,
            original_text=resume_text,
            is_master=True
        )
        db.add(resume)
        db.commit()
        db.refresh(resume)

        return {
            "id": resume.id,
            "filename": resume.filename,
            "is_master": resume.is_master,
            "characters": len(resume_text),
            "message": "Resume uploaded successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate")
async def generate_resume(
    resume_id: int,
    job_id: int,
    db: Session = Depends(get_db)
):
    """Generate ATS-optimized resume for a job."""
    try:
        resume = db.query(models.Resume).filter(models.Resume.id == resume_id).first()
        job = db.query(models.Job).filter(models.Job.id == job_id).first()

        if not resume or not job:
            raise HTTPException(status_code=404, detail="Resume or job not found")

        # Generate optimized resume
        optimized_text = await generate_ats_resume(job.job_description, resume.original_text)

        # Save resume version
        version = models.ResumeVersion(
            resume_id=resume_id,
            job_id=job_id,
            customized_text=optimized_text,
            file_path=f"uploads/resumes/versions/{resume_id}_{job_id}.pdf"
        )
        db.add(version)
        db.commit()
        db.refresh(version)

        return {
            "version_id": version.id,
            "message": "Resume version generated successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/list/{user_id}")
async def list_resumes(user_id: int, db: Session = Depends(get_db)):
    """List all resumes for a user."""
    resumes = db.query(models.Resume).filter(models.Resume.user_id == user_id).all()
    return {
        "count": len(resumes),
        "resumes": [
            {
                "id": r.id,
                "filename": r.filename,
                "is_master": r.is_master,
                "created_at": r.created_at
            }
            for r in resumes
        ]
    }


@router.get("/versions/{resume_id}")
async def get_resume_versions(resume_id: int, db: Session = Depends(get_db)):
    """Get all versions for a resume."""
    versions = db.query(models.ResumeVersion).filter(models.ResumeVersion.resume_id == resume_id).all()
    return {
        "count": len(versions),
        "versions": [
            {
                "id": v.id,
                "job_id": v.job_id,
                "ats_score": v.ats_score,
                "created_at": v.created_at
            }
            for v in versions
        ]
    }
