"""White-box tests for the US3 listing business and data layers."""

from datetime import date

from src.models import Listing
from src.services import create_listing


def test_create_listing_service_sets_owner_and_lost_status(app):
    """The service creates a Listing with normalized fields and Lost status."""
    from src.services import register_user

    # Create an owner so the test exercises the service with a real saved user.
    owner = register_user("Mason", "mason@example.com",
                          "CampusTest123!")

    # Call the business layer directly, without submitting the web form.
    listing = create_listing(
        owner,
        "  Blue backpack  ",
        "  Blue bag  ",
        "  Bags  ",
        "  Library  ",
        date(2026, 12, 1),
    )

    # Verify both persistence and the service's key US3 business rules.
    assert Listing.query.one().id == listing.id
    assert listing.owner is owner
    assert listing.title == "Blue backpack"
    assert listing.description == "Blue bag"
    assert listing.category == "Bags"
    assert listing.location == "Library"
    assert listing.status == "Lost"
