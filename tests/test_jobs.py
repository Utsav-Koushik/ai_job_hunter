def test_create_job(client):
    response = client.post("/api/v1/jobs", json={
        "title": "Software Engineer",
        "company": "Tech Corp",
        "location": "San Francisco",
        "job_url": "https://example.com/job/123"
    })
