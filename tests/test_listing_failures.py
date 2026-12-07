# Tests listing saves when the database fails. Author: Mason

from datetime import date

import pytest
from sqlalchemy import event
from sqlalchemy.exc import OperationalError

from src.extensions import db
from src.models import Listing
from src.services import create_listing, register_user


@pytest.mark.parametrize("action", ["create", "edit"])
def test_listing_outage_returns_503_and_keeps_saved_data(app, client, action):
    """A failed write must not query the database again to show an error."""
    owner = register_user("Mason", "mason@example.com", "CampusTest123!")
    listing = create_listing(
        owner, "Blue backpack", "Blue bag", "Bags", "Library",
        date(2026, 12, 1),
    )
    listing_id = listing.id
    with client.session_transaction() as session:
        session["user_id"] = owner.id

    data = {
        "title": "Changed title",
        "description": "Updated description",
        "category": "Bags",
        "location": "Student Union",
        "date_lost": "2026-12-01",
    }
    path = (
        "/listings/create" if action == "create"
        else f"/listings/{listing_id}/edit"
    )
    write_type = "INSERT" if action == "create" else "UPDATE"
    message = (
        "Listing creation is temporarily unavailable." if action == "create"
        else "Listing update is temporarily unavailable."
    )
    database_down = False

    def fail_after_write(conn, cursor, statement, parameters, context, many):
        nonlocal database_down
        if statement.lstrip().upper().startswith(write_type):
            database_down = True
        if database_down:
            raise OperationalError(
                statement, parameters, Exception("private database details")
            )

    engine = db.engine
    event.listen(engine, "before_cursor_execute", fail_after_write)
    try:
        response = client.post(path, data=data)
    finally:
        event.remove(engine, "before_cursor_execute", fail_after_write)

    assert database_down
    assert response.status_code == 503
    assert message in response.get_data(as_text=True)
    assert b"private database details" not in response.data
    db.session.expire_all()
    saved = db.session.scalars(db.select(Listing)).all()
    assert len(saved) == 1
    assert saved[0].id == listing_id
    assert saved[0].title == "Blue backpack"
    assert saved[0].location == "Library"
