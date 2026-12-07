# Tests the individual listing detail page (US8). Author: Carlos

from datetime import date

from src.extensions import db
from src.models import Listing
from src.services import register_user


def create_listing(owner, **overrides):
    values = {
        "title": "Blue backpack",
        "description": "A blue backpack with a silver laptop sleeve.",
        "category": "Bags",
        "location": "Central Library",
        "date_lost": date(2026, 12, 1),
        "status": "Lost",
    }
    values.update(overrides)
    listing = Listing(owner=owner, **values)
    db.session.add(listing)
    db.session.commit()
    return listing


def sign_in(client):
    user = register_user("Carlos", "carlos@example.com", "CampusTest123!")
    response = client.post("/login", data={
        "email": user.email,
        "password": "CampusTest123!",
    })
    assert response.status_code == 302
    return user


def test_catalog_links_to_stable_detail_page(client):
    owner = sign_in(client)
    listing = create_listing(owner)

    catalog = client.get("/")
    detail_path = f"/listings/{listing.id}"
    detail = client.get(detail_path)

    assert catalog.status_code == 200
    assert f'href="{detail_path}"' in catalog.get_data(as_text=True)
    assert detail.status_code == 200
    assert b"<h1>Blue backpack</h1>" in detail.data
    assert b"A blue backpack with a silver laptop sleeve." in detail.data
    assert b"<dt>Category</dt>" in detail.data
    assert b"<dd>Bags</dd>" in detail.data
    assert b"<dt>Location</dt>" in detail.data
    assert b"<dd>Central Library</dd>" in detail.data
    assert b"<dt>Date lost</dt>" in detail.data
    assert b"<dd>2026-12-01</dd>" in detail.data
    assert b"<dt>Status</dt>" in detail.data
    assert b"<dd>Lost</dd>" in detail.data
    assert b'href="/">Back to catalog</a>' in detail.data
    assert client.get(detail_path).status_code == 200


def test_detail_page_shows_current_listing_status(client):
    owner = sign_in(client)
    listing = create_listing(owner, status="Found")

    response = client.get(f"/listings/{listing.id}")

    assert response.status_code == 200
    assert b"<dd>Found</dd>" in response.data


def test_anonymous_visitor_is_redirected_from_detail_page(client, app):
    with app.app_context():
        owner = register_user("Carlos", "carlos@example.com", "CampusTest123!")
        listing = create_listing(owner)
        listing_id = listing.id

    response = client.get(f"/listings/{listing_id}")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_missing_or_deleted_listing_shows_helpful_404(client):
    owner = sign_in(client)
    listing = create_listing(owner)
    db.session.delete(listing)
    db.session.commit()

    for listing_id in (listing.id, listing.id + 1000):
        response = client.get(f"/listings/{listing_id}")

        assert response.status_code == 404
        assert b"<h1>Listing not found</h1>" in response.data
        assert b"may have been deleted" in response.data
        assert b'href="/">Return to catalog</a>' in response.data
