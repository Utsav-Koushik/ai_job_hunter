"""Trip routes."""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.trips.schemas import TripCreate, TripUpdate, TripResponse
from app.trips.service import TripService
from app.database import get_db
from app.middleware.auth import get_current_user

router = APIRouter(prefix="/trips", tags=["trips"])


@router.post("", response_model=TripResponse, status_code=status.HTTP_201_CREATED)
async def create_trip(trip_data: TripCreate, current_user: str = Depends(get_current_user), 
                     db: Session = Depends(get_db)):
    """Create new trip."""
    trip = TripService.create_trip(db, current_user, trip_data.destination, trip_data.start_date,
                                  trip_data.end_date, trip_data.budget, trip_data.interests)
    return TripResponse.from_orm(trip)


@router.get("", response_model=list[TripResponse])
async def get_trips(skip: int = 0, limit: int = 10, current_user: str = Depends(get_current_user), 
                   db: Session = Depends(get_db)):
    """Get user trips."""
    from app.auth.service import AuthService
    user = AuthService.get_user_by_email(db, current_user)
    trips = TripService.get_user_trips(db, user.id, skip, limit)
    return [TripResponse.from_orm(trip) for trip in trips]


@router.get("/{trip_id}", response_model=TripResponse)
async def get_trip(trip_id: int, current_user: str = Depends(get_current_user), 
                  db: Session = Depends(get_db)):
    """Get trip by ID."""
    from app.auth.service import AuthService
    user = AuthService.get_user_by_email(db, current_user)
    trip = TripService.get_trip(db, trip_id, user.id)
    return TripResponse.from_orm(trip)


@router.put("/{trip_id}", response_model=TripResponse)
async def update_trip(trip_id: int, trip_data: TripUpdate, current_user: str = Depends(get_current_user), 
                     db: Session = Depends(get_db)):
    """Update trip."""
    from app.auth.service import AuthService
    user = AuthService.get_user_by_email(db, current_user)
    trip = TripService.update_trip(db, trip_id, user.id, **trip_data.model_dump(exclude_unset=True))
    return TripResponse.from_orm(trip)


@router.delete("/{trip_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_trip(trip_id: int, current_user: str = Depends(get_current_user), 
                     db: Session = Depends(get_db)):
    """Delete trip."""
    from app.auth.service import AuthService
    user = AuthService.get_user_by_email(db, current_user)
    TripService.delete_trip(db, trip_id, user.id)
