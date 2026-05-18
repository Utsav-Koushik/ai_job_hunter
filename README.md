# AI Job Hunter

Production-ready job application management and optimization platform with Claude AI integration.

## Features

- User authentication (JWT)
- Job management (save, track, apply)
- AI-powered resume optimization
- Cover letter generation
- Job matching score
- Application tracking
- Interview scheduling
- Job search analytics
- Rate limiting
- PostgreSQL database
- Docker support
- GitHub Actions CI/CD

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with ANTHROPIC_API_KEY and DATABASE_URL
python scripts/seed_db.py
make dev
```

Access: http://localhost:8000/docs

## API Endpoints

- POST /api/v1/auth/register
- POST /api/v1/auth/login
- POST /api/v1/jobs
- GET /api/v1/jobs
- GET /api/v1/jobs/{id}
- POST /api/v1/jobs/{id}/apply
- GET /api/v1/applications
- POST /api/v1/ai/optimize-resume
- POST /api/v1/ai/cover-letter/{job_id}
- POST /api/v1/ai/match-job
- GET /api/v1/analytics/stats
- GET /health

## Tech Stack

- FastAPI
- SQLAlchemy
- PostgreSQL
- Claude AI
- Docker
- pytest

## Testing

```bash
make test
```

## Deploy

```bash
make docker-up
```

## License

MIT
