def test_postgres_health(client):
    response = client.get("/health/postgres")

    assert response.status_code == 200