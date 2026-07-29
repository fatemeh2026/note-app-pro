from email_validator import EmailNotValidError, validate_email

def validater_register(data):
    username=data.get("username")
    email=data.get("email")
    password=data.get("password")

    if not username:
        return "username is required"
    if not email:
        return "email is required"
    if not password:
        return "password is required"
    
    try:
        validate_email(email, check_deliverability=False)
    except EmailNotValidError:
        return "Invalid email"
    
    if len(password) < 8:
        return "password must be at least 8 character"
    

def validater_login(data):
    email=data.get("email")
    password=data.get("password")

    if not email:
        return "email is required"
    if not password:
        return "password is required"
    return None