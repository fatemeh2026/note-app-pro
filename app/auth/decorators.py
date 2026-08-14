from functools import wraps
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.models import User
from app.permission import PERMISSION
from flask import jsonify
def permission_required(permission):
    def decorater(func):
        @wraps(func)
        @jwt_required()
        def wrapper(*args, **kwargs):

            user_id=int(get_jwt_identity())

            user=User.query.get(user_id)

            if not permission in PERMISSION.get(user.role, []):
                return jsonify ({"error":"permission denied"}), 403
            return func(*args, **kwargs)
            
        return wrapper
    return decorater