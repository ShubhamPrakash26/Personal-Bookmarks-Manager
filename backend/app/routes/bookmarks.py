from flask import Blueprint, request, abort
from flask_security import auth_required, current_user
from .. import db
from ..models import Bookmark

bp = Blueprint("bookmarks", __name__, url_prefix="/api/bookmarks")


def bookmark_to_dict(b):
    return {
        "id": b.id,
        "title": b.title,
        "url": b.url,
        "description": b.description,
        "tags": b.tags,
        "created_at": b.created_at.isoformat() if b.created_at else None,
        "updated_at": b.updated_at.isoformat() if b.updated_at else None,
    }


@bp.route("", methods=["GET"])
@auth_required("token")
def list_bookmarks():
    bookmarks = (
        Bookmark.query.filter_by(user_id=current_user.id)
        .order_by(Bookmark.created_at.desc())
        .all()
    )
    return {"items": [bookmark_to_dict(b) for b in bookmarks]}


@bp.route("", methods=["POST"])
@auth_required("token")
def create_bookmark():
    data = request.get_json() or {}
    title = data.get("title")
    url = data.get("url")

    if not title or not url:
        abort(400, description="title and url are required")

    bookmark = Bookmark(
        title=title,
        url=url,
        description=data.get("description"),
        tags=data.get("tags"),
        user_id=current_user.id,
    )
    db.session.add(bookmark)
    db.session.commit()
    return bookmark_to_dict(bookmark), 201


@bp.route("/<int:bookmark_id>", methods=["GET"])
@auth_required("token")
def get_bookmark(bookmark_id):
    bookmark = Bookmark.query.filter_by(
        id=bookmark_id,
        user_id=current_user.id,
    ).first_or_404()
    return bookmark_to_dict(bookmark)


@bp.route("/<int:bookmark_id>", methods=["PUT"])
@auth_required("token")
def update_bookmark(bookmark_id):
    bookmark = Bookmark.query.filter_by(
        id=bookmark_id,
        user_id=current_user.id,
    ).first_or_404()
    data = request.get_json() or {}

    bookmark.title = data.get("title", bookmark.title)
    bookmark.url = data.get("url", bookmark.url)
    bookmark.description = data.get("description", bookmark.description)
    bookmark.tags = data.get("tags", bookmark.tags)

    db.session.commit()
    return bookmark_to_dict(bookmark)


@bp.route("/<int:bookmark_id>", methods=["DELETE"])
@auth_required("token")
def delete_bookmark(bookmark_id):
    bookmark = Bookmark.query.filter_by(
        id=bookmark_id,
        user_id=current_user.id,
    ).first_or_404()
    db.session.delete(bookmark)
    db.session.commit()
    return {"status": "deleted"}
