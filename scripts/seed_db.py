from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.auth.models import User
from app.jobs.models import Job
from app.auth.service import AuthService
from datetime import datetime, timedelta

def seed_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    existing = db.query(User).filter(User.email == "demo@example.com").first()
    if existing:
        db.close()
        return
    
    user = User(email="demo@example.com", hashed_password=AuthService.hash_password("DemoPassword123"), full_name="Demo User", target_job_title="Software Engineer")
    db.add(user)
    db.commit()
    
    jobs_data = [
        {"title": "Senior Python Developer", "company": "Google", "location": "Mountain View", "salary_min": 150000, "salary_max": 200000},
        {"title": "Full Stack Engineer", "company": "Microsoft", "location": "Seattle", "salary_min": 140000, "salary_max": 190000},
        {"title": "Data Scientist", "company": "Meta", "location": "Menlo Park", "salary_min": 160000, "salary_max": 210000},
    ]
    
    for job_data in jobs_data:
        job = Job(user_id=user.id, **job_data, source="demo", status="saved")
        db.add(job)
    
    db.commit()
    db.close()
    print("Database seeded!")

if __name__ == "__main__":
    seed_database()
