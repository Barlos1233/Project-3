# Tests the health endpoint. Authors: Project Team, Mason

def test_health_endpoint(client):
    """Verify that the health endpoint reaches the test database."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
