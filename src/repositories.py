# Finds, saves, and deletes users and listings. Author: Mason, Baset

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


def get_listing_by_id(listing_id):
    """Find a listing using its primary key, or return None."""
    return db.session.get(Listing, listing_id)


def get_listings_by_owner_newest_first(user_id):
    """Return one account's listings ordered by most recent creation."""
    return db.session.scalars(
        db.select(Listing)
        .where(Listing.user_id == user_id)
        .order_by(Listing.created_at.desc())
    ).all()


def delete_listing(listing):
    """Remove a listing, rolling back if the database rejects the delete."""
    try:
        db.session.delete(listing)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise
