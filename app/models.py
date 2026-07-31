from werkzeug.security import check_password_hash, generate_password_hash
from datetime import datetime
from app.extensions import db

class User(db.Model):
    id=db.Column(
        db.Integer,
        primary_key=True
    )
    username=db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )
    email=db.Column(
        db.String(200),
        nullable=False,
        unique=True
    )
    password=db.Column(
        db.String,
        nullable=False
    )
    role=db.Column(
        db.String(20),
        nullable=False,
        default="user"
    )
    created_at=db.Column(
        db.DateTime,
        default=datetime.utcnow
    )
    Note=db.relationship(
        "Note",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def set_password(self, password):
        self.password= generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password, password)
    
class Note(db.Model):
    id=db.Column(
        db.Integer,
        primary_key=True
    )
    title=db.Column(
        db.String(200),
        nullable=False
    )
    content=db.Column(
        db.Text,
        nullable=False
    )
    created_at=db.Column(
        db.DateTime,
        default=datetime.utcnow
    )
    updated_at=db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )
    image=db.Column(
        db.String(255)
    )
    user_id=db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )