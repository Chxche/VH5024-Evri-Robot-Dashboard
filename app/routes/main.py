from flask import Blueprint, render_template
from app.mock_data import MOCK_ROBOTS
from app.utils import calculate_fleet_kpis

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    kpis = calculate_fleet_kpis(MOCK_ROBOTS)
    return render_template('dashboard.html', kpis=kpis)

@main_bp.route('/robots')
def catalogue():
    kpis = calculate_fleet_kpis(MOCK_ROBOTS)
    return render_template('catalogue.html', robots=MOCK_ROBOTS, kpis=kpis)