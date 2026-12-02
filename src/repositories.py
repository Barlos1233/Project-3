# Finds and saves users in the database. Author: Mason, Baset

from sqlalchemy.exc import SQLAlchemyError

from src.extensions import db
from src.models import User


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
