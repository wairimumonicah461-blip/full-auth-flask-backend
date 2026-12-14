import os

from flask import Flask, request, session, jsonify
from flask_migrate import Migrate

from models import db, bcrypt, User, Note
from notes import notes_bp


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

    # SIGNUP
    @app.post("/signup")
    def signup():
        data = request.get_json(silent=True) or {}

        username = data.get("username")
        password = data.get("password")
        password_confirmation = data.get("password_confirmation")

        if not username or not password or not password_confirmation:
            return jsonify({"errors": ["All fields are required"]}), 400

        username = username.strip()

        if not username:
            return jsonify({"errors": ["Username cannot be empty"]}), 400

        if password != password_confirmation:
            return jsonify({"errors": ["Passwords do not match"]}), 400

        if len(password) < 8:
            return jsonify(
                {"errors": ["Password must be at least 8 characters"]}
            ), 400

        if User.query.filter_by(username=username).first():
            return jsonify({"errors": ["Username already exists"]}), 409

        user = User(username=username)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        session["user_id"] = user.id

        return jsonify(user.to_dict()), 201

    # LOGIN
    @app.post("/login")
    def login():
        data = request.get_json(silent=True) or {}

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return jsonify(
                {"errors": ["Username and password are required"]}
            ), 400

        user = User.query.filter_by(username=username.strip()).first()

        if user is None or not user.check_password(password):
            return jsonify({"errors": ["Invalid username or password"]}), 401

        session.clear()
        session["user_id"] = user.id

        return jsonify(user.to_dict()), 200

    # CHECK SESSION
    @app.get("/check_session")
    def check_session():
        user_id = session.get("user_id")

        if user_id is None:
            return jsonify({}), 401

        user = db.session.get(User, user_id)

        if user is None:
            session.clear()
            return jsonify({}), 401

        return jsonify(user.to_dict()), 200

    # LOGOUT
    @app.delete("/logout")
    def logout():
        session.clear()
        return jsonify({}), 200

    app.register_blueprint(notes_bp)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(port=5555, debug=True)