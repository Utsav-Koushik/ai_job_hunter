from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.analytics.schemas import StatsResponse
from app.analytics.service import AnalyticsService
from app.database import get_db
from app.middleware.auth import get_current_user
from app.auth.service import AuthService

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/stats", response_model=StatsResponse)
async def get_stats(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    stats = AnalyticsService.update_stats(db, user.id)
    return StatsResponse.from_orm(stats)
