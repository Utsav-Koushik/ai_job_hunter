from sqlalchemy.orm import Session
from datetime import datetime
from app import models
from sqlalchemy import func


class AnalyticsService:
    """Generate analytics and reports."""

    @staticmethod
    def get_application_stats(user_id: int, db: Session) -> dict:
        """Get application statistics."""
        total_applications = db.query(models.Application).filter(
            models.Application.user_id == user_id
        ).count()

        by_status = {}
        for status in models.ApplicationStatusEnum:
            count = db.query(models.Application).filter(
                models.Application.user_id == user_id,
                models.Application.status == status
            ).count()
            by_status[status.value] = count

        return {
            "total_applications": total_applications,
            "by_status": by_status
        }

    @staticmethod
    def get_ats_analytics(user_id: int, db: Session) -> dict:
        """Get ATS score analytics."""
        applications = db.query(models.Application).filter(
            models.Application.user_id == user_id
        ).all()

        if not applications:
            return {"average_score": 0, "highest_score": 0, "lowest_score": 0}

        scores = [app.ats_score for app in applications if app.ats_score]

        return {
            "average_score": sum(scores) / len(scores) if scores else 0,
            "highest_score": max(scores) if scores else 0,
            "lowest_score": min(scores) if scores else 0,
            "total_scored": len(scores)
        }

    @staticmethod
    def get_response_rate(user_id: int, db: Session) -> dict:
        """Calculate response rate."""
        total = db.query(models.Application).filter(
            models.Application.user_id == user_id,
            models.Application.status != models.ApplicationStatusEnum.SAVED
        ).count()

        responses = db.query(models.Application).filter(
            models.Application.user_id == user_id,
            models.Application.response_received == True
        ).count()

        rate = (responses / total * 100) if total > 0 else 0

        return {
            "total_applications": total,
            "responses": responses,
            "response_rate": round(rate, 2)
        }

    @staticmethod
    def get_dashboard_summary(user_id: int, db: Session) -> dict:
        """Get complete dashboard summary."""
        return {
            "application_stats": AnalyticsService.get_application_stats(user_id, db),
            "ats_analytics": AnalyticsService.get_ats_analytics(user_id, db),
            "response_rate": AnalyticsService.get_response_rate(user_id, db)
        }


class SkillGapService:
    """Analyze skill gaps across jobs."""

    @staticmethod
    def analyze_skill_gaps(resume_text: str, job_descriptions: list, db: Session, user_id: int) -> dict:
        """Analyze skills needed for target jobs."""
        resume_skills = set(skill.strip() for skill in resume_text.lower().split() if len(skill) > 3)

        skill_frequency = {}

        for jd in job_descriptions:
            jd_lower = jd.lower()
            for word in jd_lower.split():
                if len(word) > 3 and word.isalpha():
                    skill_frequency[word] = skill_frequency.get(word, 0) + 1

        # Identify gaps
        gaps = []
        for skill, freq in sorted(skill_frequency.items(), key=lambda x: x[1], reverse=True)[:20]:
            if skill not in resume_skills:
                gaps.append({
                    "skill": skill,
                    "frequency": freq,
                    "priority": "high" if freq > 5 else "medium" if freq > 2 else "low"
                })

        return {
            "gaps": gaps,
            "total_unique_skills": len(skill_frequency),
            "matched_skills": len(resume_skills & set(skill_frequency.keys()))
        }
