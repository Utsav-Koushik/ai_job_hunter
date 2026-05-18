import os
from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


async def generate_ats_resume(job_description: str, original_resume: str) -> str:
    """Generate ATS-optimized resume for a specific job."""
    prompt = f"""You are an expert ATS (Applicant Tracking System) resume optimizer.

Given the following job description and original resume, create an optimized resume that:
1. Incorporates relevant keywords from the job description
2. Highlights matching skills and experience
3. Uses strong action verbs and quantified achievements
4. Maintains professional formatting
5. Preserves factual accuracy

Job Description:
{job_description}

Original Resume:
{original_resume}

Provide the optimized resume in a professional format."""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2000
    )
    return response.choices[0].message.content


async def generate_interview_questions(job_description: str, resume: str, num_questions: int = 10) -> list:
    """Generate interview questions based on job and resume."""
    prompt = f"""Generate {num_questions} interview questions for a candidate applying to this role:

Job Title: {job_description[:100]}...

Resume Skills: {resume[:500]}...

Generate a mix of:
- 4 Technical questions
- 3 Behavioral questions
- 3 HR/Culture fit questions

Format as a JSON array with objects containing: {{"type": "technical|behavioral|hr", "question": "..."}}"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=1500
    )
    return response.choices[0].message.content


async def generate_cover_letter(job_description: str, resume: str, company_name: str) -> str:
    """Generate a cover letter tailored to the job."""
    prompt = f"""Write a professional cover letter for this job application:

Company: {company_name}
Job Description: {job_description[:500]}...

Candidate Resume Highlights: {resume[:300]}...

The cover letter should:
1. Be personalized and compelling
2. Highlight relevant skills and achievements
3. Show genuine interest in the company
4. Be 3-4 paragraphs
5. Be ready to use

Generate the cover letter without addressing block (no "Dear Hiring Manager" etc.)."""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=1000
    )
    return response.choices[0].message.content


async def generate_recruiter_message(job_title: str, company_name: str, resume_summary: str) -> dict:
    """Generate LinkedIn and email outreach messages."""
    prompt = f"""Generate professional outreach messages for a recruiter:

Target: {job_title} at {company_name}
Candidate Summary: {resume_summary}

Create two messages:
1. LinkedIn message (150-200 words)
2. Email message (200-250 words)

Both should:
- Be personalized
- Mention specific value proposition
- Include call to action

Format as JSON: {{"linkedin": "...", "email": "..."}}"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=1000
    )
    return response.choices[0].message.content


async def generate_interview_feedback(question: str, answer: str) -> dict:
    """Generate feedback for an interview answer."""
    prompt = f"""Analyze this interview answer and provide constructive feedback:

Question: {question}

Candidate's Answer: {answer}

Provide:
1. Score (1-10)
2. Strengths
3. Areas for improvement
4. Suggested improvements

Format as JSON: {{"score": 7, "strengths": [...], "improvements": [...], "suggestions": "..."}}"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=800
    )
    return response.choices[0].message.content


async def extract_skills_from_jd(job_description: str) -> list:
    """Extract technical and soft skills from job description."""
    prompt = f"""Extract all technical and soft skills from this job description:

{job_description}

Return a JSON array of skills: ["skill1", "skill2", ...]"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=500
    )
    return response.choices[0].message.content
