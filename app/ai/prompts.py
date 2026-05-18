"""AI prompt templates."""
from datetime import datetime
from typing import List, Optional


def get_itinerary_prompt(destination: str, start_date: datetime, end_date: datetime, 
                         budget: float, interests: Optional[List[str]] = None) -> str:
    """Get itinerary generation prompt."""
    days = (end_date - start_date).days
    daily_budget = budget / days if days > 0 else budget
    
    interests_str = ", ".join(interests) if interests else "general tourism"
    
    return f"""Generate a detailed {days}-day travel itinerary for {destination}.

Travel Details:
- Destination: {destination}
- Duration: {days} days
- Total Budget: ${budget}
- Daily Budget: ${daily_budget:.2f}
- Interests: {interests_str}
- Start Date: {start_date.strftime('%Y-%m-%d')}
- End Date: {end_date.strftime('%Y-%m-%d')}

Return a JSON response with this exact structure:
{{
    "summary": "Brief overview of the trip",
    "total_estimated_cost": {budget},
    "best_time_to_visit": "Description of best time",
    "packing_tips": ["tip1", "tip2", "tip3"],
    "days": [
        {{
            "day": 1,
            "morning": "Morning activities and details",
            "afternoon": "Afternoon activities and details",
            "evening": "Evening activities and details",
            "estimated_cost": cost_in_usd
        }}
    ]
}}

Ensure all costs are realistic and fit within the daily budget. Return only valid JSON."""


def get_day_regenerate_prompt(destination: str, day: int, interests: Optional[List[str]] = None, 
                             current_itinerary: Optional[dict] = None) -> str:
    """Get day regeneration prompt."""
    interests_str = ", ".join(interests) if interests else "general tourism"
    
    context = ""
    if current_itinerary:
        context = f"\nPrevious itinerary context:\n{current_itinerary}"
    
    return f"""Regenerate Day {day} activities for a trip to {destination}.

Details:
- Destination: {destination}
- Day: {day}
- Interests: {interests_str}
{context}

Return a JSON response with this exact structure:
{{
    "day": {day},
    "morning": "Morning activities and details",
    "afternoon": "Afternoon activities and details",
    "evening": "Evening activities and details",
    "estimated_cost": cost_in_usd
}}

Return only valid JSON."""
