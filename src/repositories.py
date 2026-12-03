# Finds and saves users and listings in the database. Author: Mason, Baset

from sqlalchemy.exc import SQLAlchemyError

from src.extensions import db
from src.models import Listing, User


def get_user_by_email(email):
    """Find an account using an already-normalized email address."""
    return db.session.scalar(
        db.select(User).where(User.email == email)
    )


def get_user_by_id(user_id):
    """Find an account using its primary key."""
    return db.session.get(User, user_id)


def save_user(user):
    """Save one user, rolling back if the database rejects the operation."""
    try:
        db.session.add(user)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise
    return user


def save_listing(listing):
    """Persist a listing and roll back if the database operation fails."""
    try:
        # Commit the new row; rollback keeps the session usable after errors.
        db.session.add(listing)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise
    return listing


def get_all_listings_newest_first():
    """Return every listing ordered by its most recent creation time."""
    # The catalog uses this query so recently reported items appear first.
    return db.session.scalars(
        db.select(Listing).order_by(Listing.created_at.desc())
    ).all()
