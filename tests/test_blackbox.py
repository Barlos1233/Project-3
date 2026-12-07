# Tests listing creation through the web pages. Author: Project Team

from datetime import date

import pytest

from src.extensions import db
from src.models import Listing, User


CREDENTIALS = {"email": "mason@example.com", "password": "CampusTest123!"}
VALID_LISTING = {
    "title": "Blue backpack",
    "description": "Blue backpack with a silver laptop sleeve.",
    "category": "Bags",
    "location": "Central Library",
    "date_lost": "2026-12-01",
}


@pytest.fixture
def signed_in_user(client):
    """Register and sign in the account used to create listings."""
    registration = client.post("/register", data={
        "name": "Mason",
        "email": CREDENTIALS["email"],
        "password": CREDENTIALS["password"],
    })
    assert registration.status_code == 302

    login = client.post("/login", data=CREDENTIALS)
    assert login.status_code == 302
    assert login.headers["Location"] == "/"


def test_anonymous_user_cannot_access_listing_form(client):
    """The listing form is accessible only to authenticated users."""
    response = client.get("/listings/create")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_logged_in_user_can_create_listing_and_see_catalog(
    client, signed_in_user
):
    """A valid US3 submission appears in the catalog with Lost status."""
    response = client.post("/listings/create", data=VALID_LISTING)

    assert response.status_code == 302
    assert response.headers["Location"] == "/"

    catalog = client.get("/")
    assert catalog.status_code == 200
    assert b"Blue backpack" in catalog.data
    assert b"Blue backpack with a silver laptop sleeve." in catalog.data
    assert b"Bags" in catalog.data
    assert b"Central Library" in catalog.data
    assert b"2026-12-01" in catalog.data
    assert b"Status: Lost" in catalog.data


def test_catalog_renders_found_status_and_all_listing_details(
    client, signed_in_user
):
    """The US4 catalog shows all required details for a found listing."""
    owner = User.query.filter_by(email=CREDENTIALS["email"]).one()
    db.session.add(Listing(
        user_id=owner.id,
        title="Found catalog item",
        description="A distinctive blue cover",
        category="Books",
        location="Main Library",
        date_lost=date(2026, 12, 1),
        status="Found",
    ))
    db.session.commit()

    response = client.get("/")

    assert response.status_code == 200
    for detail in (
        b"Found catalog item",
        b"A distinctive blue cover",
        b"Category: Books",
        b"Location: Main Library",
        b"Date lost: 2026-12-01",
        b"Status: Found",
    ):
        assert detail in response.data


@pytest.mark.parametrize("field_name", [
    "title",
    "description",
    "category",
    "location",
    "date_lost",
])
def test_required_listing_fields_cannot_be_empty(
    client, signed_in_user, field_name
):
    """Invalid submissions show an error and do not add a catalog entry."""
    invalid_listing = {**VALID_LISTING, field_name: ""}

    response = client.post("/listings/create", data=invalid_listing)

    assert response.status_code == 400
    assert b"This field is required." in response.data

    catalog = client.get("/")
    assert catalog.status_code == 200
    assert b"No listings exist yet." in catalog.data
    assert b"Blue backpack" not in catalog.data
