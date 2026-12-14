import os

from flask import Flask, request, session, jsonify
from flask_migrate import Migrate

from models import db, bcrypt, User, Note


def create_app():
    app = Flask(__name__)

    # The secret key protects the login session
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-secret")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///productivity.db"

    db.init_app(app)
    bcrypt.init_app(app)
    Migrate(app, db)

    @app.get("/")
    def index():
        return {"message": "Productivity Notes API is running"}

    return app


app = create_app()


if __name__ == "__main__":
    app.run(port=5555, debug=True)