"""Trip service."""
from typing import Optional, List
from sqlalchemy.orm import Session
from app.trips.models import Trip
from app.utils.errors import NotFoundError, ForbiddenError
from app.utils.validators import validate_date_range, validate_budget
from datetime import datetime


class TripService:
    """Trip service."""
    
    @staticmethod
    def create_trip(db: Session, user_id: int, destination: str, start_date: datetime, 
                   end_date: datetime, budget: float, interests: Optional[List[str]] = None) -> Trip:
        """Create new trip."""
        validate_date_range(start_date, end_date)
        validate_budget(budget)
        
        trip = Trip(
            user_id=user_id,
            destination=destination,
            start_date=start_date,
            end_date=end_date,
            budget=budget,
            interests=interests,
            status="draft"
        )
        db.add(trip)
        db.commit()
        db.refresh(trip)
        return trip
    
    @staticmethod
    def get_trip(db: Session, trip_id: int, user_id: int) -> Trip:
        """Get trip by ID."""
        trip = db.query(Trip).filter(Trip.id == trip_id).first()
        if not trip:
            raise NotFoundError("Trip not found")
        if trip.user_id != user_id:
            raise ForbiddenError("Cannot access this trip")
        return trip
    
    @staticmethod
    def get_user_trips(db: Session, user_id: int, skip: int = 0, limit: int = 10) -> List[Trip]:
        """Get user trips."""
        return db.query(Trip).filter(Trip.user_id == user_id).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_trip(db: Session, trip_id: int, user_id: int, **kwargs) -> Trip:
        """Update trip."""
        trip = TripService.get_trip(db, trip_id, user_id)
        for key, value in kwargs.items():
            if value is not None:
                setattr(trip, key, value)
        db.commit()
        db.refresh(trip)
        return trip
    
    @staticmethod
    def update_itinerary(db: Session, trip_id: int, user_id: int, itinerary: dict) -> Trip:
        """Update trip itinerary."""
        trip = TripService.get_trip(db, trip_id, user_id)
        trip.itinerary = itinerary
        trip.status = "completed"
        db.commit()
        db.refresh(trip)
        return trip
    
    @staticmethod
    def delete_trip(db: Session, trip_id: int, user_id: int) -> None:
        """Delete trip."""
        trip = TripService.get_trip(db, trip_id, user_id)
        db.delete(trip)
        db.commit()
