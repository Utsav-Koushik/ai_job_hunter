from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class StatsResponse(BaseModel):
    user_id: int
    total_jobs_saved: int
    total_applications: int
    interviews_scheduled: int
    offers_received: int
    avg_match_score: Optional[float]
    class Config:
        from_attributes = True
