from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.applications.schemas import InterviewSchedule, TrackerResponse
from app.applications.service import ApplicationService
from app.database import get_db
from app.middleware.auth import get_current_user
from app.auth.service import AuthService

router = APIRouter(prefix="/applications", tags=["applications"])

@router.get("", response_model=list[TrackerResponse])
async def get_trackers(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    trackers = ApplicationService.get_user_trackers(db, user.id)
    return [TrackerResponse.from_orm(t) for t in trackers]

@router.post("/{tracker_id}/schedule-interview")
async def schedule_interview(tracker_id: int, schedule: InterviewSchedule, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    user = AuthService.get_user_by_email(db, current_user)
    tracker = ApplicationService.update_interview(db, tracker_id, user.id, schedule.interview_date, schedule.interview_type, schedule.notes)
    return TrackerResponse.from_orm(tracker)
