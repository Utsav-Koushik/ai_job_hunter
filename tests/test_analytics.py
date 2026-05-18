def test_get_stats(client):
    response = client.get("/api/v1/analytics/stats")
