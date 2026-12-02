# Sets up the Flask app. Authors: Project Team, Mason, Baset, Copilot

import os

from flask import Flask, g, redirect, render_template, url_for
from sqlalchemy import text

from src.extensions import csrf, db
from src.repositories import get_all_listings_newest_first
from src.routes import bp


def create_app(test_config=None) -> Flask:
    """Configure an application, with optional isolated test settings."""
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get(
            "SECRET_KEY", "local-development-only-change-me"
        ),
        SQLALCHEMY_DATABASE_URI=os.environ.get(
            "DATABASE_URL",
            "postgresql+psycopg://campus:development-only"
            "@localhost:5432/campus_lost_found",
        ),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )
    if test_config is not None:
        app.config.update(test_config)

    db.init_app(app)
    csrf.init_app(app)
    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()

    @app.get("/")
    def index():
        """Show the campus catalog and protect the page with US2 login."""
        if g.user is None:
            return redirect(url_for("main.login"))
        # Load stored reports for display in the campus catalog.
        listings = get_all_listings_newest_first()
        return render_template("index.html", listings=listings)

    @app.get("/health")
    def health():
        """Check that the application can reach its database."""
        db.session.execute(text("SELECT 1"))
        return {"status": "ok"}

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
