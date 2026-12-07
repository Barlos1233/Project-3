# Defines accounts, lost-item listings, and bookmarks. Author: Mason, Copilot

from datetime import datetime, timezone

from werkzeug.security import check_password_hash, generate_password_hash

from src.extensions import db


class User(db.Model):
    """Store an account without keeping its plain-text password."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(254), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    bookmarks = db.relationship(
        "Bookmark", back_populates="user", cascade="all, delete-orphan"
    )

    def set_password(self, password):
        """Hash the password exactly as entered."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Allow US2 to verify a password using the same hashing method."""
        return check_password_hash(self.password_hash, password)


class Listing(db.Model):
    """Store a campus lost-item report and its current status."""

    __tablename__ = "listings"

    id = db.Column(db.Integer, primary_key=True)
    # Link every listing to the account that reported the lost item.
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
    )
    # The required details users enter in the US3 creation form.
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(150), nullable=False)
    date_lost = db.Column(db.Date, nullable=False)
    # New reports start as Lost; timestamps track creation and later changes.
    status = db.Column(db.String(20), nullable=False, default="Lost")
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Expose the associated account as listing.owner and its reports as
    # user.listings.
    owner = db.relationship("User", backref="listings")
    bookmarks = db.relationship(
        "Bookmark", back_populates="listing", cascade="all, delete-orphan"
    )


class Bookmark(db.Model):
    """Associate one user with a listing they saved for later."""

    __tablename__ = "bookmarks"

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    listing_id = db.Column(
        db.Integer,
        db.ForeignKey("listings.id", ondelete="CASCADE"),
        primary_key=True,
    )
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    user = db.relationship("User", back_populates="bookmarks")
    listing = db.relationship("Listing", back_populates="bookmarks")
