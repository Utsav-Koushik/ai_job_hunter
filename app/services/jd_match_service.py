from app.services.ats_service import ATSService


class JDMatchService:
    @staticmethod
    def analyze(resume_text: str, jd_text: str):
        score = ATSService.calculate_score(resume_text, jd_text)

        resume_words = set(resume_text.lower().split())
        jd_words = set(jd_text.lower().split())

        missing_keywords = [w for w in jd_words if w not in resume_words and len(w) > 3]

        return {
            "ats_score": score,
            "missing_keywords": sorted(missing_keywords)[:20],
        }