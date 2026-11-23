import os
from flask import Flask
from app.routes.main import main_bp

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'DEV-SECRET-KEY')
    app.register_blueprint(main_bp)

    return app