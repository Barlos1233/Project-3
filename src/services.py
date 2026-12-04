# Handles accounts and the listing catalog. Author: Mason, Baset, Copilot

from sqlalchemy.exc import IntegrityError

from src.models import Listing, User
from src.repositories import (
    get_listing_categories,
    get_user_by_email,
    save_listing,
    save_user,
    search_listings,
)


class DuplicateEmailError(ValueError):
    """Report an email address that already belongs to an account."""


class InvalidCredentialsError(ValueError):
    """Report an unknown email or an incorrect password."""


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


def get_catalog(q="", category="", status=""):
    """Check the filters and load matching listings."""
    if len(q) > 200:
        raise ValueError("Search must be 200 characters or fewer.")
    if len(category) > 100:
        raise ValueError("Category must be 100 characters or fewer.")
    if status not in ("", "Lost", "Found"):
        raise ValueError("Choose Lost, Found, or All statuses.")

    return {
        "listings": search_listings(q, category, status),
        "categories": get_listing_categories(),
    }


def update_display_name(user, name):
    """Save a valid name for the signed-in user."""
    cleaned_name = (name or "").strip()
    if not 1 <= len(cleaned_name) <= 100:
        raise ValueError("Name must be between 1 and 100 characters.")

    user.name = cleaned_name
    return save_user(user)
