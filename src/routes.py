# Handles registration, login, and logout. Author: Mason, Baset

from flask import (
    Blueprint, current_app, flash, redirect, render_template, request,
    session, url_for,
)
from sqlalchemy.exc import SQLAlchemyError

from src.auth import load_current_user
from src.forms import LoginForm, RegistrationForm
from src.services import (
    DuplicateEmailError, InvalidCredentialsError, authenticate_user,
    register_user,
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
