# Tests editing, deleting, and marking listings found. Author: Project Team

from datetime import datetime, timezone
import re

import pytest
from sqlalchemy.exc import SQLAlchemyError

from src.extensions import db
from src.models import Listing


VALID_LISTING = {
    "title": "Blue backpack",
    "description": "Blue backpack with a silver laptop sleeve.",
    "category": "Bags",
    "location": "Central Library",
    "date_lost": "2026-12-01",
}


def register_and_login(client, name, email):
    """Create an account and sign it in on the given client."""
    password = "CampusTest123!"
    client.post("/register", data={
        "name": name,
        "email": email,
        "password": password,
    })
    response = client.post(
        "/login", data={"email": email, "password": password}
    )
    assert response.status_code == 302


def create_listing(client, **overrides):
    """Create a listing through the web form and return its database id."""
    client.post("/listings/create", data={**VALID_LISTING, **overrides})
    return Listing.query.order_by(Listing.id.desc()).first().id


@pytest.fixture
def owner_listing(client):
    """Sign in as the owner and create one listing."""
    register_and_login(client, "Mason", "mason@example.com")
    return create_listing(client)


@pytest.fixture
def other_client(app):
    """A second, separately signed-in user with its own session."""
    other = app.test_client()
    register_and_login(other, "Baset", "baset@example.com")
    return other


# ---------- US5: view, edit, delete ----------

def test_anonymous_user_is_redirected_from_management_pages(client):
    for path in ("/listings/mine", "/listings/1/edit"):
        response = client.get(path)
        assert response.status_code == 302
        assert response.headers["Location"] == "/login"
    assert client.post("/listings/1/delete").status_code == 302
    assert client.post("/listings/1/found").status_code == 302


def test_user_sees_only_their_own_listings(
    client, other_client, owner_listing
):
    create_listing(other_client, title="Red umbrella")

    mine = client.get("/listings/mine")

    assert b"Blue backpack" in mine.data
    assert b"Red umbrella" not in mine.data


def test_owner_can_edit_listing_and_change_is_saved(client, owner_listing):
    form = client.get(f"/listings/{owner_listing}/edit")
    assert form.status_code == 200
    assert b"Blue backpack" in form.data

    response = client.post(
        f"/listings/{owner_listing}/edit",
        data={
            **VALID_LISTING,
            "title": "  Black backpack  ",
            "location": "Student Union",
        },
    )

    assert response.status_code == 302
    listing = db.session.get(Listing, owner_listing)
    assert listing.title == "Black backpack"
    assert listing.location == "Student Union"
    assert b"Black backpack" in client.get("/").data


def test_invalid_edit_is_rejected_and_not_saved(client, owner_listing):
    response = client.post(
        f"/listings/{owner_listing}/edit",
        data={**VALID_LISTING, "title": ""},
    )

    assert response.status_code == 400
    assert db.session.get(Listing, owner_listing).title == "Blue backpack"


def test_owner_can_delete_listing(client, owner_listing):
    response = client.post(f"/listings/{owner_listing}/delete")

    assert response.status_code == 302
    assert db.session.get(Listing, owner_listing) is None
    assert b"<h3>Blue backpack</h3>" not in client.get("/").data


def test_other_user_cannot_edit_or_delete_listing(
    client, other_client, owner_listing
):
    assert other_client.get(
        f"/listings/{owner_listing}/edit"
    ).status_code == 403
    assert other_client.post(
        f"/listings/{owner_listing}/edit",
        data={**VALID_LISTING, "title": "Hijacked"},
    ).status_code == 403
    assert other_client.post(
        f"/listings/{owner_listing}/delete"
    ).status_code == 403

    listing = db.session.get(Listing, owner_listing)
    assert listing is not None
    assert listing.title == "Blue backpack"


def test_missing_listing_returns_404(client, owner_listing):
    assert client.get("/listings/9999/edit").status_code == 404
    assert client.post("/listings/9999/delete").status_code == 404
    assert client.post("/listings/9999/found").status_code == 404


# ---------- US6: mark as found ----------

def test_owner_can_mark_listing_found_and_catalog_shows_it(
    client, owner_listing
):
    response = client.post(f"/listings/{owner_listing}/found")

    assert response.status_code == 302
    assert db.session.get(Listing, owner_listing).status == "Found"
    assert b"Status: Found" in client.get("/").data
    assert b"Status: Lost" not in client.get("/").data


def test_marking_found_twice_is_harmless(client, owner_listing):
    client.post(f"/listings/{owner_listing}/found")
    response = client.post(
        f"/listings/{owner_listing}/found", follow_redirects=True
    )

    assert b"already marked found" in response.data
    assert db.session.get(Listing, owner_listing).status == "Found"


def test_other_user_cannot_mark_listing_found(
    client, other_client, owner_listing
):
    response = other_client.post(f"/listings/{owner_listing}/found")

    assert response.status_code == 403
    assert db.session.get(Listing, owner_listing).status == "Lost"


# ---------- ordering and database failures ----------

def test_my_listings_breaks_time_ties_by_newest_id(client, owner_listing):
    create_listing(client, title="Second item")
    create_listing(client, title="Third item")
    same_time = datetime(2026, 12, 1, tzinfo=timezone.utc)
    for listing in db.session.scalars(db.select(Listing)):
        listing.created_at = same_time
    db.session.commit()

    page = client.get("/listings/mine").get_data(as_text=True)

    assert re.findall(r"<h3>(.*?)</h3>", page) == [
        "Third item", "Second item", "Blue backpack",
    ]


def raise_database_error(*args, **kwargs):
    raise SQLAlchemyError("private database details")


def test_edit_database_failure_shows_friendly_error(
    client, owner_listing, monkeypatch
):
    monkeypatch.setattr("src.routes.update_listing", raise_database_error)

    response = client.post(
        f"/listings/{owner_listing}/edit",
        data={**VALID_LISTING, "title": "Changed title"},
    )

    assert response.status_code == 503
    assert b"Listing update is temporarily unavailable." in response.data
    assert b"private database details" not in response.data
    db.session.expire_all()
    assert db.session.get(Listing, owner_listing).title == "Blue backpack"


def test_delete_database_failure_keeps_listing_and_explains(
    client, owner_listing, monkeypatch
):
    monkeypatch.setattr(
        "src.routes.delete_listing_service", raise_database_error
    )

    response = client.post(
        f"/listings/{owner_listing}/delete", follow_redirects=True
    )

    assert b"Listing deletion is temporarily unavailable." in response.data
    assert b"private database details" not in response.data
    assert db.session.get(Listing, owner_listing) is not None


def test_mark_found_database_failure_keeps_status_and_explains(
    client, owner_listing, monkeypatch
):
    monkeypatch.setattr("src.routes.mark_listing_found", raise_database_error)

    response = client.post(
        f"/listings/{owner_listing}/found", follow_redirects=True
    )

    assert b"Status update is temporarily unavailable." in response.data
    assert b"private database details" not in response.data
    assert db.session.get(Listing, owner_listing).status == "Lost"
