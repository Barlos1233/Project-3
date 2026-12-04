# Finds and saves users and listings in the database. Author: Mason, Baset
from sqlalchemy import or_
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
    return search_listings()


def search_listings(q="", category="", status=""):
    """Find matching listings and keep the newest ones first."""
    query = db.select(Listing)

    if q:
        query = query.where(or_(
            Listing.title.icontains(q, autoescape=True),
            Listing.description.icontains(q, autoescape=True),
        ))
    if category:
        query = query.where(Listing.category == category)
    if status:
        query = query.where(Listing.status == status)

    query = query.order_by(Listing.created_at.desc(), Listing.id.desc())
    return db.session.scalars(query).all()


def get_listing_categories():
    """Get category choices from the full catalog."""
    return db.session.scalars(
        db.select(Listing.category).distinct().order_by(Listing.category)
    ).all()
