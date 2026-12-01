# Creates accounts and checks for duplicate emails. Author: Mason

from sqlalchemy.exc import IntegrityError

from src.models import User
from src.repositories import get_user_by_email, save_user


class DuplicateEmailError(ValueError):
    """Report an email address that already belongs to an account."""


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
