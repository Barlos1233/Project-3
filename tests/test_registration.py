# Tests registration and input errors. Author: Mason

import pytest

from src import services
from src.models import User

VALID = {
    "name": "Mason",
    "email": "mason@example.com",
    "password": "CampusTest123!",
}


def test_registration_page(client):
    response = client.get("/register")
    assert response.status_code == 200
    assert b"Create an account" in response.data


def test_register_saves_hashed_password_and_redirects(client):
    response = client.post("/register", data={
        **VALID,
        "name": " Mason ",
        "email": " MASON@EXAMPLE.COM ",
    })

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"
    user = User.query.one()
    assert user.name == "Mason"
    assert user.email == "mason@example.com"
    assert user.created_at is not None
    assert user.password_hash != VALID["password"]
    assert user.check_password(VALID["password"])
    assert not user.check_password("incorrect-password")

    landing = client.get("/login")
    assert landing.status_code == 200
    assert b"Registration successful." in landing.data
    assert b"<h1>Log in</h1>" in landing.data


@pytest.mark.parametrize("email", [
    "mason@example.com",
    " MASON@EXAMPLE.COM ",
])
def test_duplicate_email_is_rejected(client, email):
    assert client.post("/register", data=VALID).status_code == 302
    response = client.post("/register", data={**VALID, "email": email})

    assert response.status_code == 400
    assert b"Email is already registered." in response.data
    assert User.query.count() == 1


@pytest.mark.parametrize("field_name", ["name", "email", "password"])
def test_required_field_cannot_be_empty(client, field_name):
    response = client.post("/register", data={**VALID, field_name: ""})

    assert response.status_code == 400
    assert b"This field is required." in response.data
    assert User.query.count() == 0


@pytest.mark.parametrize("changes", [
    {"email": "not-an-email"},
    {"password": "short"},
    {"password": "x" * 129},
    {"name": "x" * 101},
])
def test_invalid_input_is_not_saved(client, changes):
    response = client.post("/register", data={**VALID, **changes})

    assert response.status_code == 400
    assert b'role="alert"' in response.data
    assert User.query.count() == 0


def test_password_is_not_redisplayed_after_an_error(client):
    response = client.post(
        "/register", data={**VALID, "email": "not-an-email"}
    )
    assert response.status_code == 400
    assert VALID["password"].encode() not in response.data


def test_password_spaces_are_preserved(client):
    password = "  CampusTest123!  "
    response = client.post(
        "/register", data={**VALID, "password": password}
    )
    assert response.status_code == 302
    user = User.query.one()
    assert user.check_password(password)
    assert not user.check_password(password.strip())


def test_database_duplicate_is_handled_and_session_recovers(
    client, monkeypatch
):
    assert client.post("/register", data=VALID).status_code == 302
    real_lookup = services.get_user_by_email
    calls = 0

    def miss_first_lookup(email):
        nonlocal calls
        calls += 1
        if calls == 1:
            return None
        return real_lookup(email)

    # Simulate another request registering between lookup and insertion.
    monkeypatch.setattr(services, "get_user_by_email", miss_first_lookup)
    duplicate = client.post("/register", data=VALID)
    assert duplicate.status_code == 400
    assert b"Email is already registered." in duplicate.data
    assert User.query.count() == 1

    different = client.post(
        "/register", data={**VALID, "email": "another@example.com"}
    )
    assert different.status_code == 302
    assert User.query.count() == 2


def test_csrf_token_is_required(app, client):
    app.config["WTF_CSRF_ENABLED"] = True
    response = client.post("/register", data=VALID)
    assert response.status_code == 400
    assert User.query.count() == 0
