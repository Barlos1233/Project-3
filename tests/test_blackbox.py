"""Black-box tests for creating lost-item listings (US3)."""

import pytest

from src.models import Listing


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
    client.post("/register", data={
        "name": "Mason",
        "email": CREDENTIALS["email"],
        "password": CREDENTIALS["password"],
    })
    client.post("/login", data=CREDENTIALS)


def test_anonymous_user_cannot_access_listing_form(client):
    """The listing form is accessible only to authenticated users."""
    response = client.get("/listings/create")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_logged_in_user_can_create_listing_and_see_catalog(
    client, signed_in_user
):
    """A valid US3 submission is saved and rendered in the catalog."""
    response = client.post("/listings/create", data=VALID_LISTING)

    assert response.status_code == 302
    assert response.headers["Location"] == "/"
    listing = Listing.query.one()
    assert listing.title == "Blue backpack"
    assert listing.status == "Lost"

    catalog = client.get("/")
    assert catalog.status_code == 200
    assert b"Blue backpack" in catalog.data
    assert b"Central Library" in catalog.data
    assert b"Status: Lost" in catalog.data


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
    """Every field in the US3 creation form is required."""
    invalid_listing = {**VALID_LISTING, field_name: ""}

    response = client.post("/listings/create", data=invalid_listing)

    assert response.status_code == 400
    assert b"This field is required." in response.data
    assert Listing.query.count() == 0
