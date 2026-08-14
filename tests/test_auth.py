import pytest
from unittest.mock import patch
from flask_jwt_extended import create_access_token
from datetime import timedelta
from app.auth.validators import validater_register
from app.models import User

def test_register_success(client, database): # REGISTER TESTING
    response = client.post(
        "/auth/register",
        json={
            "username": "fatemeh",
            "email": "test@gmail.com",
            "password": "12345678"
        }
    )

    assert response.status_code == 200


def test_register_duplicate_email(client,user):
    response= client.post(
        "/auth/register",
        json={
            "username": "fatemeh",
            "email": user.email,
            "password": "12345678"}
                          )
    assert response.status_code == 500

def test_register_missing_email(client):
    response=client.post(
        "/auth/register",
        json={
            "username": "fatemeh",
            "password": "12345678"
        }
    )
    assert response.status_code == 400

def test_register_missing_password(client):
    response= client.post(
        "/auth/register",
        json={
            "username": "fatemeh",
            "email": "test@gmail.com"}
                          )
    assert response.status_code == 400

def test_register_missing_username(client):
    response= client.post(
        "/auth/register",
        json={
            "email": "test@gmail.com",
            "password": "12345678"}
                          )
    assert response.status_code == 400


def test_register_invalid_email(client):

    with patch("app.auth.routes.validater_register",
               return_value=("Invalid email", 400))as mock_validator:
        
        response= client.post(
        "/auth/register",
        json={
            "username": "fatemeh",
            "email": "not_an_email",
            "password": "12345678"}
                          )
    assert response.status_code == 400
    mock_validator.assert_called_once()

def test_register_short_password(client):
    response= client.post(
        "/auth/register",
        json={
            "username": "fatemeh",
            "email": "test@gmail.com",
            "password": "123"}
                          )
    assert response.status_code == 400








def test_login_success(client, user): #LOGIN TESTER
    response= client.post("/auth/login",
                          json={
                              "email": user.email,
                              "password":"12345678"
                          })
    assert response.status_code == 200

    assert "access_token" in response.get_json()

def test_login_wrong_password(client, user):
    with patch.object(User,
                      "check_password",
                      return_value=False) as mock_check_password:
       response= client.post(
        "/auth/login",
        json={
            "email":user.email,
            "password":"wrongpassword"
        }
    )
    assert response.status_code == 401
    mock_check_password.assert_called_once()




def test_login_missing_email(client):
    response= client.post(
        "/auth/login",
        json={
            
            "password":"wrongpassword"
        }
    )
    assert response.status_code == 401

def test_login_missing_password(client): #JWT TESTING
    response= client.post(
        "/auth/login",
        json={
            "email":"test@gmail.com"
        }
    )
    assert response.status_code == 401






def test_access_protected_route(client, token):#JWT
    response = client.get(
        "/notes/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )
    assert response.status_code == 200


def test_access_without_token(client):
    response = client.get(
        "/notes/")

    
    assert response.status_code == 401


def test_access_with_invalid_token(client):
    response = client.get(
        "/notes/",
        headers={
            "Authorization": "Bearer fack.invalid.token"
        }
    )
    assert response.status_code == 422

def test_access_with_expired(client, app):
    with app.app_context():
        token=create_access_token(
            identity="1",
            expires_delta=timedelta(seconds=-1)
        )

    response=client.get(
        "/notes/",
        headers={"Authorization":F"Bearer{token}"
                 }
                 )
    assert response.status_code== 401


def test_user_access_fobidden(client, token, note):
    response=client.delete(
        f"/notes/{note.id}",
        headers={"Authorization":F"Bearer {token}"}
    )

    assert response.status_code == 403

def test_user_access_allowed(client, token):
    response= client.post("/notes/",
                          json={
                              "title":"Test note",
                              "content": "test content"
                          },
                          headers={"Authorization":F"Bearer {token}"}
                          )
    assert response.status_code == 200
    



def test_admin_access_allowd(client, admin_token, note):
    response=client.delete(
        f"/notes/{note.id}",
        headers={"Authorization":F"Bearer {admin_token}"}
    )

    assert response.status_code == 200



