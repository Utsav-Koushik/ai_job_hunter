from sqlalchemy import Column, Integer, Text
from app.database import Base


class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    resume_text = Column(Text)
    ats_score = Column(Integer, default=0)