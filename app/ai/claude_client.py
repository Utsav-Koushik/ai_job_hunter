import json
import anthropic
from app.config import get_settings
from app.utils.retry import retry
from app.utils.errors import AIServiceError

settings = get_settings()

class ClaudeClient:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        self.model = settings.claude_model
    
    @retry(max_attempts=3, initial_delay=1.0)
    async def optimize_resume(self, resume: str, job_description: str) -> dict:
        try:
            prompt = f"Optimize this resume for the job: {job_description}\n\nResume:\n{resume}\n\nReturn JSON with optimizations."
            message = self.client.messages.create(model=self.model, max_tokens=2048, messages=[{"role": "user", "content": prompt}])
            content = message.content[0].text
            return json.loads(content)
        except Exception as e:
            raise AIServiceError(f"AI error: {str(e)}")
    
    @retry(max_attempts=3, initial_delay=1.0)
    async def generate_cover_letter(self, resume: str, job_description: str, company: str) -> str:
        try:
            prompt = f"Generate a professional cover letter for {company} based on:\n\nJob: {job_description}\n\nResume: {resume}"
            message = self.client.messages.create(model=self.model, max_tokens=1024, messages=[{"role": "user", "content": prompt}])
            return message.content[0].text
        except Exception as e:
            raise AIServiceError(f"AI error: {str(e)}")
    
    @retry(max_attempts=3, initial_delay=1.0)
    async def match_job(self, resume: str, job_description: str) -> dict:
        try:
            prompt = f"Score job match (0-100) and list matching skills.\n\nResume: {resume}\n\nJob: {job_description}\n\nReturn JSON with score and skills."
            message = self.client.messages.create(model=self.model, max_tokens=1024, messages=[{"role": "user", "content": prompt}])
            content = message.content[0].text
            return json.loads(content)
        except Exception as e:
            raise AIServiceError(f"AI error: {str(e)}")
