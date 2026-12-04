# Tests display name changes. Author: Mason

import re

import pytest
from sqlalchemy.exc import SQLAlchemyError

from src.extensions import db
from src.models import User
from src.services import register_user, update_display_name


CREDENTIALS = {"email": "mason@example.com", "password": "CampusTest123!"}


@pytest.fixture
def user(app):
    return register_user("Mason", **CREDENTIALS)


@pytest.fixture
def signed_in(client, user):
    assert client.post("/login", data=CREDENTIALS).status_code == 302
    return user


@pytest.mark.parametrize("method", ["get", "post"])
def test_profile_requires_login(client, method):
    response = getattr(client, method)("/profile")
    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_profile_shows_current_name(client, signed_in):
    response = client.get("/profile")
    assert response.status_code == 200
    assert b'value="Mason"' in response.data
    assert b"Edit profile" in client.get("/").data


@pytest.mark.parametrize("name", ["  M  ", "  " + "A" * 100 + "  "])
def test_valid_name_boundaries_are_trimmed(client, signed_in, name):
    response = client.post("/profile", data={"name": name})
    assert response.status_code == 302
    assert response.headers["Location"] == "/profile"
    db.session.expire_all()
    assert signed_in.name == name.strip()


@pytest.mark.parametrize("data", [
    {}, {"name": ""}, {"name": "   "}, {"name": "A" * 101},
])
def test_invalid_name_does_not_change_account(client, signed_in, data):
    response = client.post("/profile", data=data)
    assert response.status_code == 400
    assert b'role="alert"' in response.data
    db.session.expire_all()
    assert signed_in.name == "Mason"


def test_name_persists_after_logging_in_again(client, signed_in):
    response = client.post("/profile", data={
        "name": "  Mason Updated  ",
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Display name updated." in response.data
    assert b"<span>Mason Updated</span>" in response.data
    assert b"Welcome, Mason Updated" in client.get("/").data
    assert client.post("/logout").status_code == 302
    db.session.remove()
    assert client.post("/login", data=CREDENTIALS).status_code == 302
    assert b'value="Mason Updated"' in client.get("/profile").data


def test_extra_fields_cannot_change_another_user_or_credentials(
    client, signed_in
):
    other = register_user(
        "Other student", "other@example.com", "OtherPass123!"
    )
    user_id, other_id = signed_in.id, other.id
    original_email = signed_in.email
    original_hash = signed_in.password_hash
    response = client.post(f"/profile?user_id={other_id}", data={
        "name": "Mason Updated", "user_id": other_id, "id": other_id,
        "email": "changed@example.com", "password": "DifferentPass123!",
    })
    assert response.status_code == 302
    db.session.remove()
    saved = db.session.get(User, user_id)
    assert saved.name == "Mason Updated"
    assert saved.email == original_email
    assert saved.password_hash == original_hash
    assert db.session.get(User, other_id).name == "Other student"


def test_profile_rejects_missing_csrf_token(app, client, signed_in):
    app.config["WTF_CSRF_ENABLED"] = True
    response = client.post("/profile", data={"name": "Changed"})
    assert response.status_code == 400
    db.session.expire_all()
    assert signed_in.name == "Mason"


def test_profile_accepts_valid_csrf_token(app, client, signed_in):
    app.config["WTF_CSRF_ENABLED"] = True
    html = client.get("/profile").get_data(as_text=True)
    token = re.search(r'name="csrf_token"[^>]*value="([^"]+)"', html).group(1)
    response = client.post("/profile", data={
        "name": "Mason Updated", "csrf_token": token,
    })
    assert response.status_code == 302
    db.session.expire_all()
    assert signed_in.name == "Mason Updated"


@pytest.mark.parametrize("name", ["", "   ", "A" * 101])
def test_service_rejects_invalid_names(user, name):
    with pytest.raises(ValueError, match="between 1 and 100"):
        update_display_name(user, name)
    assert user.name == "Mason"
    db.session.expire_all()
    assert user.name == "Mason"


def test_service_trims_name_before_saving(user):
    update_display_name(user, "  Mason Updated  ")
    db.session.expire_all()
    assert user.name == "Mason Updated"


def test_save_failure_rolls_back_name(client, signed_in, monkeypatch):
    def fail_commit():
        raise SQLAlchemyError("private database details")

    monkeypatch.setattr(db.session, "commit", fail_commit)
    response = client.post("/profile", data={"name": "Unsaved name"})
    assert response.status_code == 503
    assert b"Your name could not be saved. Please try again." in response.data
    assert b"private database details" not in response.data
    assert signed_in.name == "Mason"
