from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.ai.service import AIService
from app.database import get_db
from app.middleware.auth import get_current_user
from app.auth.service import AuthService

router = APIRouter(prefix="/ai", tags=["ai"])
ai_service = AIService()

class ResumeRequest(BaseModel):
    job_id: int
    resume: str

class MatchRequest(BaseModel):
    job_id: int
    resume: str

@router.post("/optimize-resume")
async def optimize_resume(req: ResumeRequest, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    result = await ai_service.optimize_resume(db, user.id, req.job_id, req.resume)
    return result

@router.post("/cover-letter/{job_id}")
async def generate_cover_letter(job_id: int, req: ResumeRequest, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    letter = await ai_service.generate_cover_letter(db, user.id, job_id, req.resume)
    return {"cover_letter": letter}

@router.post("/match-job")
async def match_job(req: MatchRequest, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    result = await ai_service.match_job(db, user.id, req.job_id, req.resume)
    return result
