# AI Job Hunter - Deployment Guide

## Local Development

### Prerequisites
- Python 3.11+
- Node.js 20+
- PostgreSQL 16
- Redis 7

### Setup

```bash
# Backend
cd ai_job_hunter
pip install -r requirements.txt
export DATABASE_URL="postgresql://user:password@localhost:5432/ai_job_hunter"
export ANTHROPIC_API_KEY="your-api-key"
alembic upgrade head
python -m uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

Visit `http://localhost:3000`

## Docker Development

```bash
docker-compose up -d
```

Backend: `http://localhost:8000`
Frontend: `http://localhost:3000`
API Docs: `http://localhost:8000/docs`

## Production Deployment

### AWS EC2 Deployment

```bash
# SSH into your EC2 instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Install Docker and Docker Compose
sudo yum update -y
sudo yum install docker -y
sudo curl -L https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m) -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Clone repository
git clone https://github.com/Utsav-Koushik/ai-job-hunter.git
cd ai-job-hunter

# Set environment variables
cat > .env.prod << 'ENVEOF'
DB_PASSWORD=your_secure_password
ANTHROPIC_API_KEY=your-api-key
ENVIRONMENT=production
DEBUG=False
ENVEOF

# Deploy
docker-compose -f docker-compose.prod.yml up -d
```

### GitHub Actions Deployment

1. Set repository secrets:
   - `DOCKER_USERNAME`
   - `DOCKER_PASSWORD`
   - `AWS_ACCESS_KEY_ID`
   - `AWS_SECRET_ACCESS_KEY`
   - `DB_PASSWORD`

2. Push to main branch to trigger CI/CD

## Database Migrations

```bash
# Create migration
alembic revision --autogenerate -m "Add new table"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## Monitoring

- Logs: `docker logs ai-job-hunter-backend-1`
- Database: Connect with pgAdmin
- Redis: Check with `redis-cli`

## SSL/TLS Setup

```bash
# Using Let's Encrypt with Certbot
docker run -it --rm -p 80:80 -p 443:443 \
  -v /etc/letsencrypt:/etc/letsencrypt \
  certbot/certbot certonly --standalone -d yourdomain.com
```

## Backup Strategy

```bash
# Database backup
docker exec postgres pg_dump -U jobhunter ai_job_hunter > backup.sql

# Restore
cat backup.sql | docker exec -i postgres psql -U jobhunter -d ai_job_hunter
```
