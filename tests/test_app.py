"""
Application test module.

Author: Project Team
"""

from src.app import create_app


def test_health_endpoint():
    """Verify that the application health endpoint responds successfully."""
    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

