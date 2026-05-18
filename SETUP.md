# Setup Instructions

## Prerequisites
- Python 3.11+
- PostgreSQL 15+

## Local Setup

1. Create venv:
   python3.11 -m venv venv
   source venv/bin/activate

2. Install:
   pip install -r requirements.txt

3. Configure:
   cp .env.example .env
   Edit .env with ANTHROPIC_API_KEY and DATABASE_URL

4. Database:
   createdb ai_job_hunter
   python scripts/seed_db.py

5. Run:
   make dev
   Visit http://localhost:8000/docs

## Commands

make install      - Install dependencies
make dev          - Dev server
make test         - Run tests
make lint         - Lint code
make clean        - Clean cache
make docker-up    - Start Docker
make docker-down  - Stop Docker
make seed         - Seed database
