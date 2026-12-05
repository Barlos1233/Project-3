# Checks account and listing forms. Author: Mason, Baset, Copilot

from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    PasswordField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Email, Length


def clean_text(value):
    """Remove surrounding whitespace from names and email addresses."""
    return (value or "").strip()


class RegistrationForm(FlaskForm):
    """Collect registration details and show field-specific errors."""

    name = StringField(
        "Name",
        filters=[clean_text],
        validators=[DataRequired(), Length(max=100)],
    )
    email = StringField(
        "Email",
        filters=[clean_text],
        validators=[DataRequired(), Length(max=254), Email()],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=8, max=128)],
    )
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    """Collect login credentials without revealing which one was wrong."""

    email = StringField(
        "Email",
        filters=[clean_text],
        validators=[DataRequired()],
    )
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Log in")


class ListingForm(FlaskForm):
    """Collect and validate the fields required for a lost-item listing."""

    # DataRequired rejects blank values, while Length enforces database limits.
    title = StringField(
        "Item name",
        filters=[clean_text],
        validators=[DataRequired(), Length(max=150)],
    )
    description = TextAreaField(
        "Description",
        filters=[clean_text],
        validators=[DataRequired(), Length(max=2000)],
    )
    category = StringField(
        "Category",
        filters=[clean_text],
        validators=[DataRequired(), Length(max=100)],
    )
    location = StringField(
        "Location",
        filters=[clean_text],
        validators=[DataRequired(), Length(max=150)],
    )
    date_lost = DateField(
        "Date lost",
        validators=[DataRequired()],
        # The HTML date input sends dates in YYYY-MM-DD format.
        format="%Y-%m-%d",
    )
    submit = SubmitField("Create listing")


class DisplayNameForm(FlaskForm):
    """Check the new display name."""

    name = StringField(
        "Display name",
        filters=[clean_text],
        validators=[DataRequired(), Length(min=1, max=100)],
    )
    submit = SubmitField("Save name")


class EditListingForm(ListingForm):
    """Reuse the listing fields and validation for editing (US5)."""

    submit = SubmitField("Save changes")
