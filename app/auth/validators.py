from email_validator import EmailNotValidError, validate_email

def validater_register(data):
    username=data.get("username")
    email=data.get("email")
    password=data.get("password")

    if not username:
        return "username is required", 400
    if not email:
        return "email is required", 400
    if not password:
        return "password is required", 400
    
    try:
        validate_email(email, check_deliverability=False)
    except EmailNotValidError:
        return "Invalid email", 400
    
    if len(password) < 8:
        return "password must be at least 8 character", 400
    

def validater_login(data):
    email=data.get("email")
    password=data.get("password")

    if not email:
        return "email is required", 401
    if not password:
        return "password is required", 401
    return None