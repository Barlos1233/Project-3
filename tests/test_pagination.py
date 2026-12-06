# Tests catalog pagination (US10). Author: Baset, Claude

from datetime import date, datetime, timedelta, timezone
import re

import pytest

from src.extensions import db
from src.models import Listing, User
from src.services import (
    InvalidPageError,
    PageOutOfRangeError,
    get_catalog,
    register_user,
)

START = datetime(2026, 1, 1, tzinfo=timezone.utc)


@pytest.fixture
def signed_in(client):
    user = register_user("Baset", "baset@example.com", "CampusTest123!")
    response = client.post("/login", data={
        "email": user.email,
        "password": "CampusTest123!",
    })
    assert response.status_code == 302
    return user


def add_listings(owner, count, category="Bags", status="Lost", prefix="Item"):
    """Add listings whose number goes up with their creation time."""
    for number in range(1, count + 1):
        db.session.add(Listing(
            owner=owner, title=f"{prefix} {number:02d}",
            description="Test listing", category=category, status=status,
            location="Library", date_lost=date(2026, 1, 1),
            created_at=START + timedelta(days=number),
        ))
    db.session.commit()


def titles(response):
    return re.findall(r"<h3>(.*?)</h3>", response.get_data(as_text=True))


def page_text(response):
    return response.get_data(as_text=True)


# Criterion 1: at most 10 listings per page
def test_page_shows_at_most_ten_listings(client, signed_in):
    add_listings(signed_in, 25)

    for page, expected in ((1, 10), (2, 10), (3, 5)):
        response = client.get(f"/?page={page}")
        assert response.status_code == 200
        assert len(titles(response)) == expected


def test_exactly_ten_listings_fit_on_one_page(client, signed_in):
    add_listings(signed_in, 10)

    response = client.get("/")

    assert len(titles(response)) == 10
    assert "Page 1 of 1" in page_text(response)
    assert 'id="next-page"' not in page_text(response)
    assert client.get("/?page=2").status_code == 404


def test_eleven_listings_need_two_pages(client, signed_in):
    add_listings(signed_in, 11)

    assert len(titles(client.get("/"))) == 10
    assert titles(client.get("/?page=2")) == ["Item 01"]


# Criterion 2: Next and Previous controls
def test_first_page_has_next_but_no_previous(client, signed_in):
    add_listings(signed_in, 25)

    html = page_text(client.get("/"))

    assert 'id="next-page"' in html
    assert 'id="previous-page"' not in html
    assert "Page 1 of 3" in html


def test_middle_page_has_both_controls(client, signed_in):
    add_listings(signed_in, 25)

    html = page_text(client.get("/?page=2"))

    assert 'href="/?page=3"' in html
    assert 'href="/?page=1"' in html
    assert "Page 2 of 3" in html


def test_last_page_has_previous_but_no_next(client, signed_in):
    add_listings(signed_in, 25)

    html = page_text(client.get("/?page=3"))

    assert 'id="previous-page"' in html
    assert 'id="next-page"' not in html
    assert "Page 3 of 3" in html


def test_single_page_has_no_navigation_links(client, signed_in):
    add_listings(signed_in, 3)

    html = page_text(client.get("/"))

    assert 'id="next-page"' not in html
    assert 'id="previous-page"' not in html
    assert "Page 1 of 1" in html


# Criteria 3 and 4: newest first, each listing exactly once
def test_pages_are_newest_first_and_cover_every_listing_once(
        client, signed_in):
    add_listings(signed_in, 25)

    seen = []
    for page in (1, 2, 3):
        seen += titles(client.get(f"/?page={page}"))

    assert seen == [f"Item {number:02d}" for number in range(25, 0, -1)]
    assert len(seen) == len(set(seen)) == 25


def test_listings_with_the_same_time_are_not_repeated_or_skipped(
        client, signed_in):
    for number in range(23):
        db.session.add(Listing(
            owner=signed_in, title=f"Tie {number:02d}", description="Same",
            category="Bags", status="Lost", location="Library",
            date_lost=date(2026, 1, 1), created_at=START,
        ))
    db.session.commit()

    seen = []
    for page in (1, 2, 3):
        seen += titles(client.get(f"/?page={page}"))

    assert sorted(seen) == [f"Tie {number:02d}" for number in range(23)]


# Criterion 5: empty catalog
def test_empty_catalog_shows_clear_message(client, signed_in):
    response = client.get("/")

    assert response.status_code == 200
    assert "No listings exist yet." in page_text(response)
    assert 'id="next-page"' not in page_text(response)


def test_page_two_of_an_empty_catalog_is_a_friendly_error(client, signed_in):
    response = client.get("/?page=2")

    assert response.status_code == 404
    assert "Page 2 does not exist. This catalog has 1 page." in (
        page_text(response)
    )


# Criterion 6: invalid or nonexistent page numbers
@pytest.mark.parametrize("value", [
    "0", "-1", "abc", "1.5", "2e1", "1 2", "+1", "٢", "00",
])
def test_invalid_page_numbers_show_a_helpful_message(
        client, signed_in, value):
    add_listings(signed_in, 15)

    response = client.get("/", query_string={"page": value})

    assert response.status_code == 400
    assert "Page must be a positive whole number." in page_text(response)
    assert 'id="first-page"' in page_text(response)
    assert titles(response) == []


@pytest.mark.parametrize("value", ["3", "999", "9" * 9, "9" * 5000])
def test_nonexistent_page_numbers_show_a_helpful_message(
        client, signed_in, value):
    add_listings(signed_in, 15)

    response = client.get("/", query_string={"page": value})

    assert response.status_code == 404
    assert "does not exist" in page_text(response)
    assert "This catalog has 2 pages." in page_text(response)
    assert 'id="first-page"' in page_text(response)


def test_blank_page_value_means_the_first_page(client, signed_in):
    add_listings(signed_in, 15)

    response = client.get("/?page=")

    assert response.status_code == 200
    assert "Page 1 of 2" in page_text(response)


def test_leading_zeros_and_spaces_are_accepted(client, signed_in):
    add_listings(signed_in, 15)

    assert "Page 2 of 2" in page_text(client.get("/?page=002"))
    assert "Page 2 of 2" in page_text(client.get("/?page=%202%20"))


# Criterion 7: search and filters survive page changes
def test_page_links_keep_search_and_filters(client, signed_in):
    add_listings(signed_in, 25, category="Bags", status="Lost", prefix="Bag")
    add_listings(signed_in, 5, category="Keys", status="Found", prefix="Key")

    html = page_text(client.get(
        "/", query_string={"q": "Bag", "category": "Bags", "status": "Lost",
                           "page": 2},
    ))

    assert "q=Bag" in html
    assert "category=Bags" in html
    assert "status=Lost" in html
    for link_id, target in (("previous-page", 1), ("next-page", 3)):
        link = re.search(rf'<a id="{link_id}"[^>]*href="([^"]+)"', html)
        assert link, link_id
        href = link.group(1).replace("&amp;", "&")
        assert f"page={target}" in href
        assert "q=Bag" in href and "category=Bags" in href
        assert "status=Lost" in href


def test_filtered_pages_only_count_matching_listings(client, signed_in):
    add_listings(signed_in, 25, category="Bags", status="Lost", prefix="Bag")
    add_listings(signed_in, 12, category="Keys", status="Found", prefix="Key")

    first = client.get("/?category=Keys")
    second = client.get("/?category=Keys&page=2")

    assert len(titles(first)) == 10
    assert titles(second) == ["Key 02", "Key 01"]
    assert "Page 2 of 2" in page_text(second)
    assert client.get("/?category=Keys&page=3").status_code == 404


def test_following_the_next_link_returns_the_next_page(client, signed_in):
    add_listings(signed_in, 25, prefix="Bag")
    html = page_text(client.get("/?q=Bag"))
    href = re.search(r'id="next-page"[^>]*href="([^"]+)"', html).group(1)

    response = client.get(href.replace("&amp;", "&"))

    assert titles(response)[0] == "Bag 15"


def test_first_page_link_on_error_keeps_filters(client, signed_in):
    add_listings(signed_in, 3)

    html = page_text(client.get("/?q=Item&status=Lost&page=9"))

    link = re.search(r'id="first-page"\s+href="([^"]+)"', html).group(1)
    assert "page=" not in link
    assert "q=Item" in link and "status=Lost" in link


def test_page_does_not_hide_filter_errors(client, signed_in):
    response = client.get("/?status=Broken&page=2")

    assert response.status_code == 400
    assert "Choose Lost, Found, or All statuses." in page_text(response)


# Service level
def test_get_catalog_reports_page_details(app, signed_in):
    add_listings(signed_in, 21)

    catalog = get_catalog(page="3")

    assert (catalog["page"], catalog["pages"], catalog["total"]) == (3, 3, 21)
    assert [item.title for item in catalog["listings"]] == ["Item 01"]


def test_get_catalog_defaults_to_the_first_page(app, signed_in):
    add_listings(signed_in, 12)

    assert get_catalog()["page"] == 1
    assert len(get_catalog()["listings"]) == 10


def test_get_catalog_rejects_bad_pages(app, signed_in):
    add_listings(signed_in, 5)

    with pytest.raises(InvalidPageError):
        get_catalog(page="0")
    with pytest.raises(PageOutOfRangeError):
        get_catalog(page="2")


def test_other_users_listings_appear_in_the_pages(client, signed_in):
    other = User(name="Other", email="other@example.com")
    other.set_password("CampusTest123!")
    add_listings(other, 12)

    assert len(titles(client.get("/"))) == 10
    assert len(titles(client.get("/?page=2"))) == 2


def test_signed_out_visitors_are_sent_to_login(client):
    response = client.get("/?page=2")

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]
