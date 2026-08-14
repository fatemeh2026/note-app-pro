import pytest
from app import create_app
from app.models import User, Note
from app.extensions import db
from werkzeug.security import generate_password_hash
from flask_jwt_extended import create_access_token
from datetime import timedelta


@pytest.fixture
def app():
    app=create_app()
    return app

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def database(app):
    with app.app_context():
        db.create_all()

        yield db

        db.session.remove()
        db.drop_all()
        


@pytest.fixture
def user(database):
   
    user=User(
        username="fatemeh",
        email="test@gmail.com",
        password=generate_password_hash("12345678"),
        role="user"
        
    )



    database.session.add(user)
    database.session.commit()
    database.session.refresh(user)

    return  user

@pytest.fixture
def token(client, user):
    response= client.post("/auth/login",
                          json={
                              "email": user.email,
                              "password": "12345678"
                          })
    print("LOGIN STATUS:", response.status_code)
    print("LOGIN BODY:", response.get_json())

    return response.get_json() ["access_token"]


@pytest.fixture
def admin_token(client, admin):
    response= client.post("/auth/login",
                              json={
                                  "email": admin.email,
                                  "password": "12345678"
                              })
        
    
    return response.get_json() ["access_token"]



@pytest.fixture
def admin(database):
        admin=User(
                    username="fatem",
                    email="admin@gmail.com",
                    password=generate_password_hash("12345678"),
                    role="admin"
                
            )
        db.session.add(admin)
        db.session.commit()
        
        return admin

@pytest.fixture
def note(database, admin):
    
        note=Note(
            title="Test note",
            content="Test content",
            user_id=admin.id
        )

        database.session.add(note)
        database.session.commit()
                
        return note

@pytest.fixture
def user_note(database, user):

     note=Note(
          title="Test user",
          content="this is a test content",
          user_id=user.id
     )

     database.session.add(note)
     database.session.commit()
     return note

