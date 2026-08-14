from flask import jsonify
from werkzeug.exceptions import HTTPException
from sqlalchemy.exc import IntegrityError


def register_error_hanler(app):

    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({
            "error":"Bad request"
        }), 400
    
    @app.errorhandler(401)
    def unauthorized(error):
        return jsonify({
            "error": "Unauthorized"
        }), 401
    
    @app.errorhandler(403)
    def forbidden (error):
        return jsonify({
            "error": "Forbidden"
        }), 403

    @app.errorhandler(404)
    def not_found (error):
        return jsonify({
            "error": " Not found"
        }), 404


    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            "error": "Internal server error"
        }), 500

    @app.errorhandler(413)
    def handle_large_file(error):
        return jsonify({
            "error": "file is too large"
        }), 413

    @app.errorhandler(409)
    def handler_integrity_error(error):
        return jsonify({
            "error":"Email already exists"
        }), 409