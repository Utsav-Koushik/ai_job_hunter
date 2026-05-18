from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class JobCreate(BaseModel):
    title: str
    company: str
    location: str
    job_url: Optional[str] = None
    description: Optional[str] = None
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    source: str = "manual"

class JobResponse(BaseModel):
    id: int
    title: str
    company: str
    location: str
    salary_min: Optional[float]
    salary_max: Optional[float]
    match_score: Optional[float]
    status: str
    created_at: datetime
    class Config:
        from_attributes = True

class ApplicationCreate(BaseModel):
    job_id: int
    cover_letter: Optional[str] = None

class ApplicationResponse(BaseModel):
    id: int
    user_id: int
    job_id: int
    status: str
    applied_at: datetime
    class Config:
        from_attributes = True
