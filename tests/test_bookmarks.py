# Tests saving, listing, and removing bookmarks (US11). Author: Carlos

from datetime import date

from src.extensions import db
from src.models import Bookmark, Listing
from src.services import register_user


def create_user(email, name="Carlos"):
    return register_user(name, email, "CampusTest123!")


def sign_in(client, email, name="Carlos"):
    user = create_user(email, name)
    response = client.post("/login", data={
        "email": email,
        "password": "CampusTest123!",
    })
    assert response.status_code == 302
    return user


def create_listing(owner, title="Blue backpack"):
    listing = Listing(
        owner=owner,
        title=title,
        description="A blue backpack with a silver laptop sleeve.",
        category="Bags",
        location="Central Library",
        date_lost=date(2026, 12, 1),
        status="Lost",
    )
    db.session.add(listing)
    db.session.commit()
    return listing


def bookmark_path(listing_id):
    return f"/listings/{listing_id}/bookmark"


def test_signed_in_user_can_save_and_view_a_listing(client):
    user = sign_in(client, "carlos@example.com")
    listing = create_listing(user)

    response = client.post(bookmark_path(listing.id))
    saved = client.get("/bookmarks")

    assert response.status_code == 302
    assert response.headers["Location"] == "/"
    assert saved.status_code == 200
    assert b"<h1>Bookmarked listings</h1>" in saved.data
    assert b"Blue backpack" in saved.data
    assert db.session.get(Bookmark, (user.id, listing.id)) is not None


def test_repeated_save_does_not_create_duplicate_bookmarks(client):
    user = sign_in(client, "carlos@example.com")
    listing = create_listing(user)

    client.post(bookmark_path(listing.id))
    response = client.post(bookmark_path(listing.id))

    assert response.status_code == 302
    assert db.session.get(Bookmark, (user.id, listing.id)) is not None
    assert Bookmark.query.count() == 1
    assert b"already bookmarked" in client.get("/").data


def test_bookmarks_persist_across_logout_and_login(client):
    user = sign_in(client, "carlos@example.com")
    listing = create_listing(user)
    client.post(bookmark_path(listing.id))

    client.post("/logout")
    login = client.post("/login", data={
        "email": user.email,
        "password": "CampusTest123!",
    })
    saved = client.get("/bookmarks")

    assert login.status_code == 302
    assert saved.status_code == 200
    assert b"Blue backpack" in saved.data


def test_removing_bookmark_keeps_the_listing(client):
    user = sign_in(client, "carlos@example.com")
    listing = create_listing(user)
    client.post(bookmark_path(listing.id))

    response = client.post(f"/bookmarks/{listing.id}/remove")

    assert response.status_code == 302
    assert response.headers["Location"] == "/bookmarks"
    assert db.session.get(Bookmark, (user.id, listing.id)) is None
    assert db.session.get(Listing, listing.id) is not None
    assert b"You have not bookmarked any listings yet." in client.get(
        "/bookmarks"
    ).data


def test_saved_listing_shows_its_current_information(client):
    user = sign_in(client, "carlos@example.com")
    listing = create_listing(user)
    client.post(bookmark_path(listing.id))
    listing.title = "Updated backpack"
    listing.status = "Found"
    db.session.commit()

    response = client.get("/bookmarks")

    assert response.status_code == 200
    assert b"Updated backpack" in response.data
    assert b"Found" in response.data
    assert b"Blue backpack" not in response.data


def test_user_cannot_view_or_remove_another_users_bookmark(client, app):
    owner = sign_in(client, "owner@example.com", "Owner")
    listing = create_listing(owner, "Owner camera")
    client.post(bookmark_path(listing.id))

    other_client = app.test_client()
    sign_in(other_client, "other@example.com", "Other")
    other_saved = other_client.get("/bookmarks")
    remove = other_client.post(f"/bookmarks/{listing.id}/remove")
    owner_saved = client.get("/bookmarks")

    assert other_saved.status_code == 200
    assert b"Owner camera" not in other_saved.data
    assert remove.status_code == 302
    assert db.session.get(Bookmark, (owner.id, listing.id)) is not None
    assert b"Owner camera" in owner_saved.data


def test_deleting_listing_cascades_its_bookmarks(client):
    owner = sign_in(client, "carlos@example.com")
    listing = create_listing(owner)
    client.post(bookmark_path(listing.id))

    response = client.post(f"/listings/{listing.id}/delete")

    assert response.status_code == 302
    assert db.session.get(Listing, listing.id) is None
    assert db.session.get(Bookmark, (owner.id, listing.id)) is None


def test_bookmark_routes_require_login(client):
    for path in ("/bookmarks", bookmark_path(1)):
        if path == "/bookmarks":
            response = client.get(path)
        else:
            response = client.post(path)
        assert response.status_code == 302
        assert response.headers["Location"] == "/login"

    response = client.post("/bookmarks/1/remove")
    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_cannot_bookmark_a_missing_listing(client):
    sign_in(client, "carlos@example.com")

    response = client.post(bookmark_path(9999))

    assert response.status_code == 404
