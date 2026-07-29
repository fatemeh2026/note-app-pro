from functools import wraps
from flask_jwt_extended import get_jwt_identity
from flask import jsonify
from app.models import Note


def note_owner_required(func):
    @wraps(func)
    def wrapper(note_id, *args, **kwargs):
        
        user_id=int(get_jwt_identity())

        note=Note.query.filter_by(id=note_id).first()
        
        if not note:
            return jsonify({"error": "Note not found"}), 404
        
        if note.user_id != user_id:
            return jsonify({"error": "forbidden"}), 403
        
        return func(note, *args, **kwargs)
    return wrapper


