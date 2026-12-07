# Handles accounts, listings, and the catalog. Author: Mason, Baset, Copilot

from sqlalchemy.exc import IntegrityError

from src.models import Bookmark, Listing, User
from src.repositories import (
    count_listings,
    delete_bookmark as delete_bookmark_record,
    delete_listing as delete_listing_record,
    get_bookmark_by_user_and_listing,
    get_bookmarked_listings,
    get_listing_by_id,
    get_listing_categories,
    get_listings_by_owner_newest_first,
    get_user_by_email,
    save_bookmark,
    save_listing,
    save_user,
    search_listings,
)

PAGE_SIZE = 10


class DuplicateEmailError(ValueError):
    """Report an email address that already belongs to an account."""


class InvalidCredentialsError(ValueError):
    """Report an unknown email or an incorrect password."""


class ListingNotFoundError(LookupError):
    """Report a listing id that does not exist."""


class ListingPermissionError(PermissionError):
    """Report an attempt to change a listing owned by someone else."""


class ListingAlreadyFoundError(ValueError):
    """Report an attempt to mark a listing that is already Found."""


def register_user(name, email, password):
    """Create an account from validated form data."""
    normalized_email = email.strip().lower()

    if get_user_by_email(normalized_email) is not None:
        raise DuplicateEmailError("Email is already registered.")

    user = User(name=name.strip(), email=normalized_email)
    user.set_password(password)

    try:
        return save_user(user)
    except IntegrityError:
        # Another request may have registered this email after our lookup.
        # The repository has already rolled back the failed transaction.
        if get_user_by_email(normalized_email) is not None:
            raise DuplicateEmailError(
                "Email is already registered."
            ) from None
        raise


def authenticate_user(email, password):
    """Return the user for valid credentials or raise an error."""
    user = get_user_by_email(email.strip().lower())

    if user is None or not user.check_password(password):
        raise InvalidCredentialsError("Invalid email or password.")

    return user


def create_listing(owner, title, description, category, location, date_lost):
    """Apply US3 business rules and save a listing for the signed-in owner."""
    # Trim user-entered text, attach the authenticated owner, and explicitly
    # initialize the status before handing the record to the data layer.
    listing = Listing(
        owner=owner,
        title=title.strip(),
        description=description.strip(),
        category=category.strip(),
        location=location.strip(),
        date_lost=date_lost,
        status="Lost",
    )
    return save_listing(listing)


class InvalidPageError(ValueError):
    """Raised when the page number is not a positive whole number."""


class PageOutOfRangeError(InvalidPageError):
    """Raised when the page number is past the last available page."""


def _parse_page(page):
    """Turn the page text into a positive whole number."""
    text = str(page).strip() or "1"
    digits = text.lstrip("0")
    if not (text.isascii() and text.isdigit()) or not digits:
        raise InvalidPageError("Page must be a positive whole number.")
    # A very long number is far past any real page and is not converted.
    return int(digits) if len(digits) <= 9 else None


def get_catalog(q="", category="", status="", page="1"):
    """Check the filters and load one page of matching listings."""
    if len(q) > 200:
        raise ValueError("Search must be 200 characters or fewer.")
    if len(category) > 100:
        raise ValueError("Category must be 100 characters or fewer.")
    if status not in ("", "Lost", "Found"):
        raise ValueError("Choose Lost, Found, or All statuses.")
    page_number = _parse_page(page)

    total = count_listings(q, category, status)
    pages = max(1, -(-total // PAGE_SIZE))
    if page_number is None or page_number > pages:
        raise PageOutOfRangeError(
            f"Page {str(page).strip()[:12]} does not exist. "
            f"This catalog has {pages} page{'s' if pages != 1 else ''}."
        )

    return {
        "listings": search_listings(
            q, category, status,
            limit=PAGE_SIZE, offset=(page_number - 1) * PAGE_SIZE,
        ),
        "categories": get_listing_categories(),
        "page": page_number,
        "pages": pages,
        "total": total,
    }


def update_display_name(user, name):
    """Save a valid name for the signed-in user."""
    cleaned_name = (name or "").strip()
    if not 1 <= len(cleaned_name) <= 100:
        raise ValueError("Name must be between 1 and 100 characters.")

    user.name = cleaned_name
    return save_user(user)


def get_user_listings(user):
    """US5: return only the listings that belong to the given user."""
    return get_listings_by_owner_newest_first(user.id)


def get_user_bookmarks(user):
    """US11: return the listings bookmarked by one signed-in user."""
    return get_bookmarked_listings(user.id)


def add_bookmark(user, listing_id):
    """Save a listing once for a user, including under concurrent requests."""
    listing = get_listing_by_id(listing_id)
    if listing is None:
        raise ListingNotFoundError("Listing not found.")

    if get_bookmark_by_user_and_listing(user.id, listing_id) is not None:
        return False

    bookmark = Bookmark(user=user, listing=listing)
    try:
        save_bookmark(bookmark)
    except IntegrityError:
        if get_bookmark_by_user_and_listing(user.id, listing_id) is not None:
            return False
        raise
    return True


def remove_bookmark(user, listing_id):
    """Remove only the signed-in user's bookmark, if one exists."""
    bookmark = get_bookmark_by_user_and_listing(user.id, listing_id)
    if bookmark is None:
        return False
    delete_bookmark_record(bookmark)
    return True


def get_owned_listing(listing_id, user):
    """Return a listing if it exists and belongs to the user.

    Every edit, delete, and status change goes through this check so that
    one user can never modify another user's listing.
    """
    listing = get_listing_by_id(listing_id)

    if listing is None:
        raise ListingNotFoundError("Listing not found.")
    if listing.user_id != user.id:
        raise ListingPermissionError(
            "You can only change your own listings."
        )

    return listing


def get_listing(listing_id):
    """Return a listing for its public detail page or report it missing."""
    listing = get_listing_by_id(listing_id)
    if listing is None:
        raise ListingNotFoundError("Listing not found.")
    return listing


def update_listing(
    listing_id,
    user,
    title,
    description,
    category,
    location,
    date_lost,
):
    """US5: apply edited fields to a listing owned by the user."""
    listing = get_owned_listing(listing_id, user)

    listing.title = title.strip()
    listing.description = description.strip()
    listing.category = category.strip()
    listing.location = location.strip()
    listing.date_lost = date_lost
    return save_listing(listing)


def delete_listing(listing_id, user):
    """US5: delete a listing owned by the user."""
    listing = get_owned_listing(listing_id, user)
    delete_listing_record(listing)


def mark_listing_found(listing_id, user):
    """US6: change an owned listing's status from Lost to Found."""
    listing = get_owned_listing(listing_id, user)

    if listing.status == "Found":
        raise ListingAlreadyFoundError("This item is already marked found.")

    listing.status = "Found"
    return save_listing(listing)
