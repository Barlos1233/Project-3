# Handles accounts and lost-item listing routes. Author: Mason, Baset, Copilot

from flask import (
    Blueprint, abort, current_app, flash, redirect, render_template, request,
    g, session, url_for,
)
from sqlalchemy.exc import SQLAlchemyError

from src.auth import load_current_user, login_required
from src.forms import (
    DisplayNameForm,
    EditListingForm,
    ListingForm,
    LoginForm,
    RegistrationForm,
)
from src.services import (
    DuplicateEmailError,
    InvalidCredentialsError,
    ListingAlreadyFoundError,
    ListingNotFoundError,
    ListingPermissionError,
    authenticate_user,
    add_bookmark as add_bookmark_service,
    create_listing as create_listing_service,
    delete_listing as delete_listing_service,
    get_listing,
    get_user_bookmarks,
    get_owned_listing,
    get_user_listings,
    mark_listing_found,
    register_user,
    remove_bookmark as remove_bookmark_service,
    update_display_name,
    update_listing,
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


def _owned_listing_or_abort(listing_id):
    """Load the signed-in user's listing or stop with 404 / 403."""
    try:
        return get_owned_listing(listing_id, g.user)
    except ListingNotFoundError:
        abort(404)
    except ListingPermissionError:
        abort(403)


@bp.get("/listings/mine")
@login_required
def my_listings():
    """US5: show only the signed-in user's own listings."""
    return render_template(
        "my_listings.html", listings=get_user_listings(g.user)
    )


@bp.get("/listings/<int:listing_id>")
@login_required
def listing_detail(listing_id):
    """US8: show the complete details for one catalog listing."""
    try:
        listing = get_listing(listing_id)
    except ListingNotFoundError:
        return render_template("listing_not_found.html"), 404
    return render_template("listing_detail.html", listing=listing)


@bp.get("/bookmarks")
@login_required
def bookmarks():
    """US11: show only the signed-in user's saved listings."""
    try:
        listings = get_user_bookmarks(g.user)
    except SQLAlchemyError:
        current_app.logger.exception("Could not load bookmarks")
        return "Bookmarks are temporarily unavailable. Please try again.", 503
    return render_template("bookmarks.html", listings=listings)


@bp.post("/listings/<int:listing_id>/bookmark")
@login_required
def add_bookmark(listing_id):
    """US11: save a listing for the signed-in user."""
    try:
        added = add_bookmark_service(g.user, listing_id)
    except ListingNotFoundError:
        abort(404)
    except SQLAlchemyError:
        current_app.logger.exception("Could not save bookmark")
        return "Bookmark could not be saved. Please try again.", 503

    flash(
        "Listing saved to bookmarks."
        if added else "This listing is already bookmarked."
    )
    return redirect(url_for("index"))


@bp.post("/bookmarks/<int:listing_id>/remove")
@login_required
def remove_bookmark(listing_id):
    """US11: remove the signed-in user's bookmark, not its listing."""
    try:
        removed = remove_bookmark_service(g.user, listing_id)
    except SQLAlchemyError:
        current_app.logger.exception("Could not remove bookmark")
        return "Bookmark could not be removed. Please try again.", 503

    flash("Bookmark removed." if removed else "Bookmark was not saved.")
    return redirect(url_for("main.bookmarks"))


@bp.route("/listings/<int:listing_id>/edit", methods=["GET", "POST"])
@login_required
def edit_listing(listing_id):
    """US5: show the edit form and save changes to an owned listing."""
    listing = _owned_listing_or_abort(listing_id)
    form = EditListingForm(obj=listing)

    if form.validate_on_submit():
        try:
            update_listing(
                listing_id,
                g.user,
                form.title.data,
                form.description.data,
                form.category.data,
                form.location.data,
                form.date_lost.data,
            )
        except SQLAlchemyError:
            current_app.logger.exception(
                "Listing update database operation failed"
            )
            flash("Listing update is temporarily unavailable.")
            return render_template(
                "edit_listing.html", form=form, listing=listing
            ), 503
        else:
            flash(f'"{form.title.data}" was updated.')
            return redirect(url_for("main.my_listings"))

    status = 400 if request.method == "POST" else 200
    return render_template(
        "edit_listing.html", form=form, listing=listing
    ), status


@bp.post("/listings/<int:listing_id>/delete")
@login_required
def delete_listing(listing_id):
    """US5: permanently delete an owned listing."""
    listing = _owned_listing_or_abort(listing_id)
    title = listing.title

    try:
        delete_listing_service(listing_id, g.user)
    except SQLAlchemyError:
        current_app.logger.exception(
            "Listing delete database operation failed"
        )
        flash("Listing deletion is temporarily unavailable.")
        return redirect(url_for("main.my_listings"))
    flash(f'"{title}" was deleted.')
    return redirect(url_for("main.my_listings"))


@bp.post("/listings/<int:listing_id>/found")
@login_required
def mark_found(listing_id):
    """US6: mark an owned listing as Found."""
    _owned_listing_or_abort(listing_id)

    try:
        listing = mark_listing_found(listing_id, g.user)
    except ListingAlreadyFoundError as error:
        flash(str(error))
    except SQLAlchemyError:
        current_app.logger.exception(
            "Listing status database operation failed"
        )
        flash("Status update is temporarily unavailable.")
    else:
        flash(f'"{listing.title}" was marked as found.')
    return redirect(url_for("main.my_listings"))
