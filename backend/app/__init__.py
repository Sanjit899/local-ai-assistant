from flask import Flask
from flask_cors import CORS
from .config import Config
from pymongo import MongoClient

mongo_client = None
db = None

def create_app():
    global mongo_client, db

    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS (frontend will connect)
    CORS(app)

    # MongoDB connection
    mongo_client = MongoClient(app.config["MONGO_URI"])
    db = mongo_client[app.config["DB_NAME"]]

    print("✅ MongoDB Connected")

    # Register routes (we will create next)
    from .routes.main_routes import main_bp
    app.register_blueprint(main_bp)

    return app