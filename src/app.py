# Sets up the Flask app. Authors: Project Team, Mason, Baset, Copilot

import os

from flask import Flask, g, redirect, render_template, request, url_for
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from src.extensions import csrf, db
from src.routes import bp
from src.services import InvalidPageError, PageOutOfRangeError, get_catalog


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
        """Show the catalog with optional search and filters."""
        if g.user is None:
            return redirect(url_for("main.login"))

        filters = {
            name: request.args.get(name, "").strip()
            for name in ("q", "category", "status")
        }
        page = request.args.get("page", "1").strip() or "1"
        catalog = {
            "listings": [], "categories": [], "page": 1, "pages": 1,
        }
        filter_error = None
        page_error = False
        status_code = 200

        try:
            catalog = get_catalog(**filters, page=page)
        except PageOutOfRangeError as error:
            filter_error = str(error)
            page_error = True
            status_code = 404
        except InvalidPageError as error:
            filter_error = str(error)
            page_error = True
            status_code = 400
        except ValueError as error:
            filter_error = str(error)
            status_code = 400
        except SQLAlchemyError:
            db.session.rollback()
            app.logger.exception("Could not load the catalog")
            return (
                "Catalog is temporarily unavailable. Please try again.",
                503,
            )

        return render_template(
            "index.html",
            **catalog,
            **filters,
            filter_error=filter_error,
            page_error=page_error,
        ), status_code

    @app.get("/health")
    def health():
        """Check that the application can reach its database."""
        db.session.execute(text("SELECT 1"))
        return {"status": "ok"}

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
