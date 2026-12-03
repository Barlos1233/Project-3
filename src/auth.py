# Tracks the signed-in user and protects routes. Author: Baset

from functools import wraps

from flask import flash, g, redirect, session, url_for

from src.repositories import get_user_by_id


def load_current_user():
    """Store the signed-in user (or None) on flask.g for this request."""
    user_id = session.get("user_id")
    g.user = get_user_by_id(user_id) if user_id is not None else None
    if user_id is not None and g.user is None:
        # The account no longer exists, so drop the stale session.
        session.clear()


def login_required(view):
    """Redirect visitors who are not signed in to the login page."""
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if g.get("user") is None:
            flash("Please log in to continue.")
            return redirect(url_for("main.login"))
        return view(*args, **kwargs)

    return wrapped_view
