# Handles accounts and lost-item listing routes. Author: Mason, Baset, Copilot

from flask import (
    Blueprint, current_app, flash, redirect, render_template, request,
    g, session, url_for,
)
from sqlalchemy.exc import SQLAlchemyError

from src.auth import load_current_user, login_required
from src.forms import (
    DisplayNameForm, ListingForm, LoginForm, RegistrationForm,
)
from src.services import (
    DuplicateEmailError, InvalidCredentialsError, authenticate_user,
    create_listing as create_listing_service, register_user,
    update_display_name,
)

bp = Blueprint("main", __name__)
bp.before_app_request(load_current_user)


@bp.route("/register", methods=["GET", "POST"])
def register():
    """Create an account or display validation errors."""
    form = RegistrationForm()

    if form.validate_on_submit():
        try:
            register_user(form.name.data, form.email.data, form.password.data)
        except DuplicateEmailError as error:
            form.email.errors.append(str(error))
        except SQLAlchemyError:
            current_app.logger.exception(
                "Registration database operation failed"
            )
            flash("Registration is temporarily unavailable. Please try again.")
            return render_template("register.html", form=form), 503
        else:
            flash("Registration successful.")
            return redirect(url_for("main.login"))

    status = 400 if request.method == "POST" else 200
    return render_template("register.html", form=form), status


@bp.route("/login", methods=["GET", "POST"])
def login():
    """Sign a user in or display an error for invalid credentials."""
    if session.get("user_id") is not None:
        return redirect(url_for("index"))

    form = LoginForm()

    if form.validate_on_submit():
        try:
            user = authenticate_user(form.email.data, form.password.data)
        except InvalidCredentialsError as error:
            form.password.errors.append(str(error))
        except SQLAlchemyError:
            current_app.logger.exception("Login database operation failed")
            flash("Login is temporarily unavailable. Please try again.")
            return render_template("login.html", form=form), 503
        else:
            session.clear()
            session["user_id"] = user.id
            return redirect(url_for("index"))

    status = 400 if request.method == "POST" else 200
    return render_template("login.html", form=form), status


@bp.post("/logout")
def logout():
    """End the current session and return to the login page."""
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("main.login"))


@bp.route("/listings/create", methods=["GET", "POST"])
@login_required
def create_listing():
    """Show the US3 creation form and save valid listings."""
    form = ListingForm()

    # Validate submitted fields before asking the service to create a record.
    if form.validate_on_submit():
        try:
            # g.user is populated by the request hook and protected by
            # login_required, so the new listing is tied to this account.
            listing = create_listing_service(
                g.user,
                form.title.data,
                form.description.data,
                form.category.data,
                form.location.data,
                form.date_lost.data,
            )
        except SQLAlchemyError:
            # Report database failures instead of pretending creation worked.
            current_app.logger.exception(
                "Listing database operation failed"
            )
            flash("Listing creation is temporarily unavailable.")
            return render_template("create_listing.html", form=form), 503
        else:
            # Return to the catalog, where the newly saved item is displayed.
            flash(f'"{listing.title}" was created.')
            return redirect(url_for("index"))

    # Show field errors for invalid submissions.
    status = 400 if request.method == "POST" else 200
    return render_template("create_listing.html", form=form), status


@bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    """Let the signed-in user change their own display name."""
    form = DisplayNameForm()
    if request.method == "GET":
        form.name.data = g.user.name

    if form.validate_on_submit():
        try:
            update_display_name(g.user, form.name.data)
        except ValueError as error:
            form.name.errors.append(str(error))
        except SQLAlchemyError:
            current_app.logger.exception("Display name update failed")
            return (
                "Your name could not be saved. Please try again.",
                503,
            )
        else:
            flash("Display name updated.")
            return redirect(url_for("main.profile"))

    status = 400 if request.method == "POST" else 200
    return render_template("profile.html", form=form), status
