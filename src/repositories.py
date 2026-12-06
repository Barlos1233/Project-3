# Finds, saves, and deletes users and listings. Author: Mason, Baset
from sqlalchemy import or_
from sqlalchemy.exc import SQLAlchemyError

from src.extensions import db
from src.models import Bookmark, Listing, User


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


def _filtered_listings(q="", category="", status=""):
    """Build the query shared by searching and counting."""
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
    return query


def count_listings(q="", category="", status=""):
    """Count every listing that matches the search and filters."""
    matching = _filtered_listings(q, category, status).subquery()
    return db.session.scalar(db.select(db.func.count()).select_from(matching))


def search_listings(q="", category="", status="", limit=None, offset=0):
    """Find matching listings, newest first, optionally one page at a time."""
    query = _filtered_listings(q, category, status).order_by(
        Listing.created_at.desc(), Listing.id.desc()
    )
    if limit is not None:
        query = query.limit(limit).offset(offset)
    return db.session.scalars(query).all()


def get_listing_categories():
    """Get category choices from the full catalog."""
    return db.session.scalars(
        db.select(Listing.category).distinct().order_by(Listing.category)
    ).all()


def get_listing_by_id(listing_id):
    """Find a listing using its primary key, or return None."""
    return db.session.get(Listing, listing_id)


def get_bookmark_by_user_and_listing(user_id, listing_id):
    """Find a user's saved bookmark for a listing."""
    return db.session.get(Bookmark, (user_id, listing_id))


def get_bookmarked_listings(user_id):
    """Return one user's saved listings, newest bookmark first."""
    return db.session.scalars(
        db.select(Listing)
        .join(Bookmark, Bookmark.listing_id == Listing.id)
        .where(Bookmark.user_id == user_id)
        .order_by(Bookmark.created_at.desc(), Listing.id.desc())
    ).all()


def save_bookmark(bookmark):
    """Save a bookmark and roll back if the database rejects it."""
    try:
        db.session.add(bookmark)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise
    return bookmark


def delete_bookmark(bookmark):
    """Remove a bookmark without deleting its listing."""
    try:
        db.session.delete(bookmark)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise


def get_listings_by_owner_newest_first(user_id):
    """Return one account's listings ordered by most recent creation."""
    return db.session.scalars(
        db.select(Listing)
        .where(Listing.user_id == user_id)
        .order_by(Listing.created_at.desc(), Listing.id.desc())
    ).all()


def delete_listing(listing):
    """Remove a listing, rolling back if the database rejects the delete."""
    try:
        db.session.delete(listing)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise
