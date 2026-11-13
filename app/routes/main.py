from flask import Blueprint, render_template, request
from app.mock_data import MOCK_ROBOTS
from app.utils import calculate_fleet_kpis, filter_robots

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    kpis = calculate_fleet_kpis(MOCK_ROBOTS)
    return render_template('dashboard.html', kpis=kpis)

@main_bp.route('/robots')
def catalogue():
    purpose = request.args.get('purpose', '')
    organisation = request.args.get('organisation', '')
    building_type = request.args.get('building_type', '')
    status = request.args.get('status', '')

    filtered_robots = filter_robots(
        MOCK_ROBOTS,
        purpose=purpose,
        organisation=organisation,
        building_type=building_type,
        status=status
    )
    kpis = calculate_fleet_kpis(filtered_robots)

    return render_template(
        'catalogue.html',
        robots=filtered_robots,
        kpis=kpis,
        selected_purpose=purpose,
        selected_org=organisation,
        selected_building=building_type,
        selected_status=status
    )