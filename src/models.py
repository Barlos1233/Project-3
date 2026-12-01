# Defines user accounts and password helpers. Author: Mason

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

    def set_password(self, password):
        """Hash the password exactly as entered."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Allow US2 to verify a password using the same hashing method."""
        return check_password_hash(self.password_hash, password)
