from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config
from pathlib import Path

db=SQLAlchemy()

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    from app import models  # Import models to register them with SQLAlchemy
    # Initialize the database
    db.init_app(app)
    with app.app_context():
        db.create_all()  # Create database tables for our data models

    # Import and register blueprints here
    return app
