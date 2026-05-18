# API Examples

## Auth

POST /api/v1/auth/register
{ "email": "user@example.com", "password": "SecurePass123", "full_name": "John" }

POST /api/v1/auth/login
{ "email": "user@example.com", "password": "SecurePass123" }

## Jobs

POST /api/v1/jobs
{ "title": "Senior Engineer", "company": "Google", "location": "NYC", "salary_min": 150000 }

GET /api/v1/jobs
GET /api/v1/jobs/{id}
POST /api/v1/jobs/{id}/apply

## AI

POST /api/v1/ai/optimize-resume
{ "job_id": 1, "resume": "..." }

POST /api/v1/ai/cover-letter/{job_id}
{ "resume": "..." }

POST /api/v1/ai/match-job
{ "job_id": 1, "resume": "..." }

## Applications

GET /api/v1/applications
POST /api/v1/applications/{id}/schedule-interview

## Analytics

GET /api/v1/analytics/stats
