from flask import Flask, render_template
from app.mock_data import MOCK_ROBOTS
from app.utils import calculate_fleet_kpis

def create_app():
    app = Flask(__name__)

    @app.route('/')
    def index():
        kpis = calculate_fleet_kpis(MOCK_ROBOTS)
        return render_template('dashboard.html', kpis=kpis)

    return app