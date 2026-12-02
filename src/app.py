"""
Create and configure the Flask application.

Author: Project Team
"""

from flask import Flask
from routes import bp


def create_app() -> Flask:
    app = Flask(__name__)

    app.register_blueprint(bp)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)