import os
import logging
from logging.handlers import RotatingFileHandler
from flask import Flask, render_template, request
from app.seed import seed_db 
from app.routes.main import main_bp



def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'DEV-SECRET-KEY')
    app.register_blueprint(main_bp)

    os.makedirs("logs", exist_ok=True)
    file_handler = RotatingFileHandler("logs/app.log", maxBytes=102400, backupCount=5)

    file_handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] in %(module)s: %(message)s"))
    file_handler.setLevel(logging.INFO)
    app.logger.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.info("Evri Robotics Dashboard started")

    @app.errorhandler(404)
    def not_found(error):
        app.logger.warning(f"404 not found: {request.path}")
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def not_found(error):
        app.logger.warning(f"500 not found: {request.path}")
        return render_template("errors/500.html"), 500

    seed_db()
    return app
