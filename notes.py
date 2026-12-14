from flask import Blueprint, request, session, jsonify

from models import db, Note


notes_bp = Blueprint("notes", __name__)


# LIST the logged-in user's notes, one page at a time
@notes_bp.get("/notes")
def get_notes():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"errors": ["Authentication required"]}), 401

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)

    if page < 1 or per_page < 1:
        return jsonify(
            {"errors": ["page and per_page must be positive integers"]}
        ), 400

    pagination = Note.query.filter_by(user_id=user_id).order_by(
        Note.id
    ).paginate(page=page, per_page=min(per_page, 100), error_out=False)

    return jsonify({
        "notes": [note.to_dict() for note in pagination.items],
        "total": pagination.total,
        "page": pagination.page,
        "per_page": pagination.per_page,
        "pages": pagination.pages,
    }), 200


# CREATE a note for the logged-in user
@notes_bp.post("/notes")
def create_note():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"errors": ["Authentication required"]}), 401

    data = request.get_json(silent=True) or {}

    title = data.get("title")
    content = data.get("content")
    category = data.get("category", "General")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"errors": ["Title is required"]}), 400

    if not isinstance(content, str) or not content.strip():
        return jsonify({"errors": ["Content is required"]}), 400

    if not isinstance(category, str) or not category.strip():
        return jsonify({"errors": ["Category cannot be empty"]}), 400

    note = Note(
        title=title.strip(),
        content=content.strip(),
        category=category.strip(),
        user_id=user_id,
    )

    db.session.add(note)
    db.session.commit()

    return jsonify(note.to_dict()), 201