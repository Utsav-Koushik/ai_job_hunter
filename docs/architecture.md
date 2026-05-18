# Architecture

## System Design

FastAPI REST API -> PostgreSQL + Claude AI Integration

## Modules

- auth: User registration, login, JWT
- jobs: Job CRUD, saving, applying
- ai: Resume optimization, cover letters, job matching
- applications: Application tracking, interviews
- analytics: Job search statistics

## Database

Users: id, email, password, full_name, skills, target_job_title
Jobs: id, user_id, title, company, location, salary, description, status, match_score
Applications: id, user_id, job_id, status, applied_at
Trackers: id, user_id, job_id, interview_date, status
Stats: id, user_id, total_jobs, total_apps, interviews, offers, avg_score

## API Flow

1. User registers/logs in
2. User saves jobs
3. AI optimizes resume for job
4. AI generates cover letter
5. User applies to job
6. Application tracked
7. Interview scheduled
8. Analytics updated
