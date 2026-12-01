# Handles registration and the temporary login page. Author: Mason

from flask import (
    Blueprint, current_app, flash, redirect, render_template, request, url_for,
)
from sqlalchemy.exc import SQLAlchemyError

from src.forms import RegistrationForm
from src.services import DuplicateEmailError, register_user

bp = Blueprint("main", __name__)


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


@bp.get("/login")
def login():
    """Provide the US1 redirect destination until US2 adds authentication."""
    return render_template("login.html")
