from flask import Blueprint, render_template, request, redirect, url_for
from app.db import get_robots, get_maintenance_logs_by_robot, resolve_maintenance_log
from app.utils import calculate_fleet_kpis

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    robots = get_robots()
    kpis = calculate_fleet_kpis(robots)
    return render_template('dashboard.html', kpis=kpis)

@main_bp.route('/robots')
def catalogue():
    purpose = request.args.get('purpose', '')
    organisation = request.args.get('organisation', '')
    building_type = request.args.get('building_type', '')
    status = request.args.get('status', '')

    robots = get_robots(purpose=purpose, organisation=organisation, building_type=building_type, status=status)
    kpis = calculate_fleet_kpis(robots)
    logs_by_robot = get_maintenance_logs_by_robot()

    return render_template(
        'catalogue.html',
        robots=robots,
        kpis=kpis,
        logs_by_robot=logs_by_robot,
        selected_purpose=purpose,
        selected_org=organisation,
        selected_building=building_type,
        selected_status=status
    )

@main_bp.route('/maintenance/<int:log_id>/resolve', methods=['POST'])
def resolve_log(log_id):
    resolve_maintenance_log(log_id)

    return redirect(url_for('main.catalogue'))