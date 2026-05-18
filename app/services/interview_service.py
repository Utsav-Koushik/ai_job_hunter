from app.services.openai_service import ask_ai


class InterviewService:
    @staticmethod
    def generate_questions(skill: str):
        prompt = f"Generate 10 interview questions and answers for {skill}."
        return ask_ai(prompt)