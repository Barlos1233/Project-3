# Creates accounts and lost-item listings. Author: Mason, Baset, Copilot

from sqlalchemy.exc import IntegrityError

from src.models import Listing, User
from src.repositories import get_user_by_email, save_listing, save_user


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
