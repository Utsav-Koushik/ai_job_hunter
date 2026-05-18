from sqlalchemy.orm import Session
from app.ai.claude_client import ClaudeClient
from app.jobs.service import JobService
from app.auth.service import AuthService

class AIService:
    def __init__(self):
        self.client = ClaudeClient()
    
    async def optimize_resume(self, db: Session, user_id: int, job_id: int, resume: str) -> dict:
        job = JobService.get_job(db, job_id)
        return await self.client.optimize_resume(resume, job.description or f"{job.title} at {job.company}")
    
    async def generate_cover_letter(self, db: Session, user_id: int, job_id: int, resume: str) -> str:
        job = JobService.get_job(db, job_id)
        return await self.client.generate_cover_letter(resume, job.description or f"{job.title}", job.company)
    
    async def match_job(self, db: Session, user_id: int, job_id: int, resume: str) -> dict:
        job = JobService.get_job(db, job_id)
        result = await self.client.match_job(resume, job.description or f"{job.title} at {job.company}")
        JobService.update_job_status(db, job_id, user_id, "matched")
        return result
