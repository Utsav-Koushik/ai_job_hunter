from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class InterviewSchedule(BaseModel):
    job_id: int
    interview_date: datetime
    interview_type: str
    notes: Optional[str] = None

class TrackerResponse(BaseModel):
    id: int
    job_id: int
    status: str
    interview_date: Optional[datetime]
    created_at: datetime
    class Config:
        from_attributes = True
