from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.sql import func
from app.database import Base

class ApplicationTracker(Base):
    __tablename__ = "application_tracking"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    resume_version = Column(String, nullable=True)
    interview_date = Column(DateTime, nullable=True)
    interview_type = Column(String, nullable=True)
    notes = Column(Text, nullable=True)
    status = Column(String, default="applied")
    follow_up_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
