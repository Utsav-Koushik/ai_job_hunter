"""AI prompt templates for Job Hunter."""

def get_match_prompt(title: str, resume: str) -> str:
    """Get job matching prompt."""
    return f"""Score job match (0-100) and list matching skills.

Job Title: {title}
Resume: {resume}

Return JSON with score and skills."""
