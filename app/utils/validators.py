import re
from datetime import datetime
from app.utils.errors import ValidationError

def validate_email(email: str) -> str:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        raise ValidationError("Invalid email format")
    return email

def validate_password(password: str) -> str:
    if len(password) < 8:
        raise ValidationError("Password must be at least 8 characters")
    if not any(c.isupper() for c in password):
        raise ValidationError("Password must contain uppercase")
    if not any(c.islower() for c in password):
        raise ValidationError("Password must contain lowercase")
    if not any(c.isdigit() for c in password):
        raise ValidationError("Password must contain digit")
    return password

def validate_job_title(title: str) -> str:
    if len(title) < 2 or len(title) > 100:
        raise ValidationError("Job title must be 2-100 characters")
    return title
