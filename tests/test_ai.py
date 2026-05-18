def test_job_matching():
    from app.ai.prompts import get_match_prompt
    prompt = get_match_prompt("Software Engineer", "5 years Python")
    assert "Software Engineer" in prompt
    assert "Python" in prompt
