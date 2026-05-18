"""Trip schemas."""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Dict, Any


class DayItinerary(BaseModel):
    """Day itinerary."""
    day: int
    morning: str
    afternoon: str
    evening: str
    estimated_cost: float


class ItineraryResponse(BaseModel):
    """AI generated itinerary."""
    summary: str
    total_estimated_cost: float
    best_time_to_visit: str
    packing_tips: List[str]
    days: List[DayItinerary]


class TripCreate(BaseModel):
    """Create trip request."""
    destination: str
    start_date: datetime
    end_date: datetime
    budget: float
    interests: Optional[List[str]] = None


class TripUpdate(BaseModel):
    """Update trip request."""
    destination: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    budget: Optional[float] = None
    interests: Optional[List[str]] = None


class TripResponse(BaseModel):
    """Trip response."""
    id: int
    user_id: int
    destination: str
    start_date: datetime
    end_date: datetime
    budget: float
    interests: Optional[List[str]]
    itinerary: Optional[ItineraryResponse]
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True
