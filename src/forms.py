# Checks the registration and login forms. Author: Mason, Baset

from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField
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
