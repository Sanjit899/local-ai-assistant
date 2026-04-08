import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    MONGO_URI = os.getenv("MONGO_URI")
    DB_NAME = os.getenv("DB_NAME")

    UPLOAD_FOLDER = os.path.join(os.getcwd(), "backend", "uploads")
    ALLOWED_EXTENSIONS = {"pdf", "txt"}