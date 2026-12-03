# Tests login, logout, and route protection. Author: Baset

import pytest

from src.auth import login_required
from src.models import User

CREDENTIALS = {"email": "mason@example.com", "password": "CampusTest123!"}


@pytest.fixture
def user(app):
    """Create one saved account to log in with."""
    from src.services import register_user
    return register_user("Mason", CREDENTIALS["email"],
                         CREDENTIALS["password"])


def test_login_page(client):
    response = client.get("/login")
    assert response.status_code == 200
    assert b"<h1>Log in</h1>" in response.data


def test_valid_login_redirects_home(client, user):
    response = client.post("/login", data=CREDENTIALS)

    assert response.status_code == 302
    assert response.headers["Location"] == "/"
    with client.session_transaction() as session:
        assert session["user_id"] == user.id
    assert b"Welcome, Mason" in client.get("/").data


def test_email_is_trimmed_and_case_insensitive(client, user):
    response = client.post("/login", data={
        **CREDENTIALS, "email": " MASON@EXAMPLE.COM ",
    })
    assert response.status_code == 302


@pytest.mark.parametrize("changes", [
    {"password": "wrong-password"},
    {"email": "nobody@example.com"},
])
def test_invalid_credentials_show_error(client, user, changes):
    response = client.post("/login", data={**CREDENTIALS, **changes})

    assert response.status_code == 400
    assert b"Invalid email or password." in response.data
    with client.session_transaction() as session:
        assert "user_id" not in session


@pytest.mark.parametrize("field_name", ["email", "password"])
def test_required_fields_cannot_be_empty(client, user, field_name):
    response = client.post("/login", data={**CREDENTIALS, field_name: ""})

    assert response.status_code == 400
    assert b"This field is required." in response.data


def test_logout_ends_session(client, user):
    client.post("/login", data=CREDENTIALS)
    response = client.post("/logout")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"
    with client.session_transaction() as session:
        assert "user_id" not in session
    assert client.get("/").status_code == 302


def test_logout_requires_post(client):
    assert client.get("/logout").status_code == 405


def test_logged_in_user_skips_login_page(client, user):
    client.post("/login", data=CREDENTIALS)
    response = client.get("/login")
    assert response.status_code == 302
    assert response.headers["Location"] == "/"


def test_deleted_account_session_is_dropped(client, user, app):
    client.post("/login", data=CREDENTIALS)
    from src.extensions import db
    db.session.delete(User.query.one())
    db.session.commit()

    assert client.get("/").status_code == 302
    with client.session_transaction() as session:
        assert "user_id" not in session


def test_login_required_blocks_anonymous_users(app, client, user):
    @app.get("/protected")
    @login_required
    def protected():
        return "secret"

    anonymous = client.get("/protected")
    assert anonymous.status_code == 302
    assert anonymous.headers["Location"] == "/login"

    client.post("/login", data=CREDENTIALS)
    assert client.get("/protected").data == b"secret"


def test_login_csrf_token_is_required(app, client, user):
    app.config["WTF_CSRF_ENABLED"] = True
    assert client.post("/login", data=CREDENTIALS).status_code == 400
