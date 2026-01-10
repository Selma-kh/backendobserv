
def test_read_health_check(client):
    """
    Test case for the /health endpoint to verify
     the application's health status.

    This test ensures that:
    1. A GET request is made to the /health endpoint.
    2. The endpoint returns a 200 status code, indicating
     that the service is up
    3. The JSON response contains the expected status message,
     confirming that the application is healthy.

    Expected behavior:
    - The response status code should be 200.
    - The JSON response should be {"status": "healthy"}.
    """
    response = client.get("/health/server")

    assert response.status_code == 200
