from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Initialize SQLAlchemy (DB setup, can be swapped for other DBs later)
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'  # In-memory for now
    db.init_app(app)

    from .views import main
    app.register_blueprint(main)

    return app
