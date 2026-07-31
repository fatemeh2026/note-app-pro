from dotenv import load_dotenv
from datetime import timedelta
import os

load_dotenv()

class Config:
    SECRET_KEY=os.getenv("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI=os.getenv("SQLALCHEMY_DATABASE_URI")
    JWT_SECRET_KEY=os.getenv("JWT_SECRET_KEY")
    UPLOAD_FOLDER= "uploads"
    JWT_ACCESS_TOKEN_EXPIRES=timedelta(hours=1)
    SQLALCHEMY_TRACK_MODIFICATIONS=False
    MAX_CONTENT_LENGTH= 2 * 1024 * 1024

