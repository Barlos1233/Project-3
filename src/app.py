"""
Create and configure the Flask application.

Author: Project Team
"""

from flask import Flask


def create_app() -> Flask:
    """Create and configure the application instance."""
    app = Flask(__name__)

    @app.get("/")
    def index():
        return {"message": "Project API"}

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

