# Deployment

## AWS EC2

ssh -i key.pem ubuntu@ip
sudo apt update && sudo apt install python3.11 postgresql nginx
git clone <repo>
cd ai_job_hunter
python3.11 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env && nano .env
python scripts/seed_db.py
pip install gunicorn
gunicorn app.main:app -w 4 -b 0.0.0.0:8000

## Docker

make docker-up
