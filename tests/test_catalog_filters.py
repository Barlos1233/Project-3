# Tests catalog search and filters. Author: Mason

from datetime import date, datetime, timezone
import re

import pytest
from sqlalchemy import event
from sqlalchemy.exc import SQLAlchemyError

from src.extensions import db
from src.models import Listing, User
from src.services import register_user


@pytest.fixture
def signed_in(client):
    user = register_user("Mason", "mason@example.com", "CampusTest123!")
    response = client.post("/login", data={
        "email": user.email,
        "password": "CampusTest123!",
    })
    assert response.status_code == 302
    return user


@pytest.fixture
def catalog(signed_in):
    other = User(name="Another user", email="other@example.com")
    other.set_password("CampusTest123!")
    rows = [
        ("Blue backpack", "Canvas bag", "Bags", "Lost", 1, signed_in),
        ("Red backpack", "Silver laptop sleeve", "Bags", "Found", 2,
         signed_in),
        ("Silver laptop", "Blue protective case", "Electronics", "Lost",
         3, other),
        ("Campus keys", "100% label and key_tag", "Keys", "Found", 3,
         other),
    ]
    for title, description, category, status, day, owner in rows:
        db.session.add(Listing(
            owner=owner, title=title, description=description,
            category=category, status=status, location="Library",
            date_lost=date(2026, 12, 1),
            created_at=datetime(2026, 12, day, tzinfo=timezone.utc),
        ))
    db.session.commit()


def titles(response):
    return re.findall(r"<h3>(.*?)</h3>", response.get_data(as_text=True))


@pytest.mark.parametrize("filters, expected", [
    ({}, ["Campus keys", "Silver laptop", "Red backpack", "Blue backpack"]),
    ({"q": "BACKPACK"}, ["Red backpack", "Blue backpack"]),
    ({"q": "  bLuE  "}, ["Silver laptop", "Blue backpack"]),
    ({"q": "slee"}, ["Red backpack"]),
    ({"category": "Bags"}, ["Red backpack", "Blue backpack"]),
    ({"status": "Lost"}, ["Silver laptop", "Blue backpack"]),
    ({"status": "Found"}, ["Campus keys", "Red backpack"]),
    ({"q": "backpack", "category": "Bags", "status": "Found"},
     ["Red backpack"]),
    ({"q": "backpack", "category": "Electronics", "status": "Found"}, []),
    ({"q": "%"}, ["Campus keys"]),
    ({"q": "_"}, ["Campus keys"]),
    ({"q": "nothing-matches"}, []),
    ({"q": "   ", "category": " Bags ", "status": " Lost "},
     ["Blue backpack"]),
])
def test_catalog_results(client, catalog, filters, expected):
    response = client.get("/", query_string=filters)
    assert response.status_code == 200
    assert titles(response) == expected
    if not expected:
        assert b"No listings match your search and filters." in response.data


def test_filter_values_and_all_categories_remain_visible(client, catalog):
    response = client.get("/", query_string={
        "q": "  blue  ", "category": "Bags", "status": "Lost",
    })
    html = response.get_data(as_text=True)
    assert 'value="blue"' in html
    for value in ("Bags", "Lost"):
        assert re.search(
            rf'<option\b[^>]*value="{value}"[^>]*\bselected', html
        )
    for category in ("Bags", "Electronics", "Keys"):
        assert html.count(f'<option value="{category}"') == 1


def test_clear_link_restores_full_catalog(client, catalog):
    filtered = client.get("/?q=backpack&category=Bags&status=Found")
    assert titles(filtered) == ["Red backpack"]
    tag = re.search(
        r'<a\b[^>]*id="clear-filters"[^>]*>',
        filtered.get_data(as_text=True),
    ).group()
    target = re.search(r'href="([^"]*)"', tag).group(1)
    assert target == "/"
    cleared = client.get(target)
    assert titles(cleared) == [
        "Campus keys", "Silver laptop", "Red backpack", "Blue backpack",
    ]
    assert 'value=""' in cleared.get_data(as_text=True)


def test_empty_catalog_keeps_original_message(client, signed_in):
    response = client.get("/")
    assert response.status_code == 200
    assert b"No listings exist yet." in response.data
    assert titles(response) == []


@pytest.mark.parametrize("filters", [
    {"q": "x" * 201},
    {"category": "x" * 101},
    {"status": "invalid"},
])
def test_invalid_filters_show_error_without_results(client, catalog, filters):
    response = client.get("/", query_string=filters)
    assert response.status_code == 400
    assert b'role="alert"' in response.data
    assert titles(response) == []


def test_anonymous_search_redirects_to_login(client):
    response = client.get("/?q=backpack&status=Lost")
    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_database_failure_shows_friendly_error(client, signed_in, monkeypatch):
    engine = db.engine

    def database_down(*args):
        raise SQLAlchemyError("private database details")

    def unavailable(**filters):
        event.listen(engine, "before_cursor_execute", database_down)
        raise SQLAlchemyError("private database details")

    monkeypatch.setattr("src.app.get_catalog", unavailable)
    try:
        response = client.get("/?q=backpack")
    finally:
        if event.contains(engine, "before_cursor_execute", database_down):
            event.remove(engine, "before_cursor_execute", database_down)
    assert response.status_code == 503
    assert b"Catalog is temporarily unavailable. Please try again." in (
        response.data
    )
    assert b"private database details" not in response.data
