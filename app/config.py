from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "postgresql://user:password@localhost:5432/ai_job_hunter"
    sqlalchemy_echo: bool = False
    secret_key: str = "your-secret-key"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    anthropic_api_key: str = ""
    claude_model: str = "claude-3-5-sonnet-20241022"
    api_v1_prefix: str = "/api/v1"
    debug: bool = False
    rate_limit_requests: int = 100
    rate_limit_period: int = 60
    linkedin_email: str = ""
    linkedin_password: str = ""
    indeed_api_key: str = ""
    class Config:
        env_file = ".env"
        case_sensitive = False

@lru_cache()
def get_settings() -> Settings:
    return Settings()
