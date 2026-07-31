from flask import Flask
from config import Config
from app.extensions import db, jwt, migrate
from app.models import User, Note
from app.errors import register_error_hanler
from app.logger import set_logger
import logging

def create_app():
    app= Flask(__name__)

    app.config.from_object(Config)
    app.config["UPLOAD_FOLDER"]= "uploads"

    handler = set_logger()
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    register_error_hanler(app)

    from app.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")

    from app.notes import notes_bp
    app.register_blueprint(notes_bp, url_prefix="/notes")

    
    return app