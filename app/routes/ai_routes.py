from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.database import SessionLocal
from app import models
from app.services.ats_service import ATSService
from app.services.ai_service import (
    generate_interview_questions,
    generate_cover_letter,
    generate_recruiter_message,
    generate_interview_feedback
)

router = APIRouter()


class MatchRequest(BaseModel):
    resume_id: int
    job_id: int


class CoverLetterRequest(BaseModel):
    job_id: int
    user_id: int


class InterviewRequest(BaseModel):
    job_id: int
    user_id: int
    num_questions: int = 10


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/match-jd")
async def match_job_description(request: MatchRequest, db: Session = Depends(get_db)):
    """Calculate ATS score and match resume with job description."""
    try:
        resume = db.query(models.Resume).filter(models.Resume.id == request.resume_id).first()
        job = db.query(models.Job).filter(models.Job.id == request.job_id).first()

        if not resume or not job:
            raise HTTPException(status_code=404, detail="Resume or job not found")

        ats = ATSService()
        ats_score = ats.calculate_score(resume.original_text, job.job_description)
        keyword_match = ats.calculate_keyword_match_score(resume.original_text, job.job_description)
        callback_probability = ats.predict_callback_probability(ats_score, keyword_match)

        return {
            "ats_score": ats_score,
            "keyword_match": keyword_match,
            "callback_probability": round(callback_probability * 100, 2),
            "recommendation": "Strong Match" if ats_score > 75 else "Good Match" if ats_score > 60 else "Fair Match" if ats_score > 50 else "Weak Match"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/interview-questions")
async def get_interview_questions(request: InterviewRequest, db: Session = Depends(get_db)):
    """Generate interview questions based on job description."""
    try:
        resume = db.query(models.Resume).filter(models.Resume.user_id == request.user_id).first()
        job = db.query(models.Job).filter(models.Job.id == request.job_id).first()

        if not resume or not job:
            raise HTTPException(status_code=404, detail="Resume or job not found")

        questions = await generate_interview_questions(job.job_description, resume.original_text, request.num_questions)

        return {
            "job_id": request.job_id,
            "questions": questions,
            "message": "Interview questions generated successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/cover-letter")
async def generate_cover_letter_api(request: CoverLetterRequest, db: Session = Depends(get_db)):
    """Generate cover letter for a job."""
    try:
        job = db.query(models.Job).filter(models.Job.id == request.job_id).first()
        resume = db.query(models.Resume).filter(models.Resume.user_id == request.user_id).first()

        if not job or not resume:
            raise HTTPException(status_code=404, detail="Job or resume not found")

        letter = await generate_cover_letter(job.job_description, resume.original_text, job.company)

        cover_letter = models.CoverLetter(
            user_id=request.user_id,
            job_id=request.job_id,
            company_name=job.company,
            content=letter
        )
        db.add(cover_letter)
        db.commit()

        return {
            "id": cover_letter.id,
            "content": letter,
            "message": "Cover letter generated successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/recruiter-message")
async def get_recruiter_message(job_id: int, user_id: int, db: Session = Depends(get_db)):
    """Generate recruiter outreach messages."""
    try:
        job = db.query(models.Job).filter(models.Job.id == job_id).first()
        resume = db.query(models.Resume).filter(models.Resume.user_id == user_id).first()

        if not job or not resume:
            raise HTTPException(status_code=404, detail="Job or resume not found")

        messages = await generate_recruiter_message(job.title, job.company, resume.original_text[:200])

        return {
            "job_id": job_id,
            "messages": messages,
            "message": "Recruiter messages generated successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/interview-feedback")
async def get_interview_feedback(question: str, answer: str, db: Session = Depends(get_db)):
    """Get feedback on interview answer."""
    try:
        feedback = await generate_interview_feedback(question, answer)
        return feedback
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
