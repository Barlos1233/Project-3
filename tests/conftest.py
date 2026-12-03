# Sets up a test app and database. Author: Mason

import pytest

from src.app import create_app
from src.extensions import db


@pytest.fixture
def app():
    """Use a new in-memory database without touching development data."""
    application = create_app({
        "TESTING": True,
        "SECRET_KEY": "registration-test-only",
        "SQLALCHEMY_DATABASE_URI": "sqlite://",
        "WTF_CSRF_ENABLED": False,
    })
    with application.app_context():
        yield application
        db.session.remove()
        db.engine.dispose()


@pytest.fixture
def client(app):
    """Provide a test client for the isolated application."""
    return app.test_client()
