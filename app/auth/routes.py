from flask import jsonify, request
from app.extensions import db
from app.models import User
from app.auth import auth_bp
from flask_jwt_extended import create_access_token
from app.auth.validators import validater_login,validater_register
from flask import current_app

@auth_bp.route("/register", methods=['POST'])
def register():

    data= request.get_json()

    error=validater_register(data)
    if error:
        message, status_code= error
        return {"error": message}, status_code
    

    username=data.get("username")
    email=data.get("email")
    password=data.get("password")

    user=User(
        username=username,
        email=email,
        
    )
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    current_app.logger.info(
        f"User {user.email} registered in "
    )

    return jsonify ({"message": "User created"}), 200

@auth_bp.route("/login", methods=['POST'])
def login():

    data= request.get_json()

    error=validater_login(data)
    if error:
        message, status_code= error
        return {"error": message}, status_code

    email=data.get("email")
    password=data.get("password")

    user=User.query.filter_by(email=email).first()
    if not user:
        return jsonify ({"error":"Invalid credentials"}), 401
    
    if not user.check_password(password):
        return jsonify ({"error":"Invalid credentials"}), 401
    
    
    access_token= create_access_token(identity=str(user.id))

    current_app.logger.info(
        f"User {user.email} logged in "
    )
    

    return jsonify({"access_token": access_token}), 200