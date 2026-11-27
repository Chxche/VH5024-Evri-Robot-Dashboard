from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, session
from app.db import get_robots, get_maintenance_logs_by_robot, resolve_maintenance_log, get_locations, add_robot, delete_robot, get_fleet_kpis, get_user_by_username
from app.forms import RobotForm, LoginForm
from app.auth import login_required, admin_required
from werkzeug.security import check_password_hash
import sqlite3

main_bp = Blueprint('main', __name__)

@main_bp.route('/dashboard')
@login_required
def dashboard():
    kpis = get_fleet_kpis()
    return render_template('dashboard.html', kpis=kpis)

@main_bp.route('/')
@login_required
def catalogue():
    purpose = request.args.get('purpose', '')
    organisation = request.args.get('organisation', '')
    building_type = request.args.get('building_type', '')
    status = request.args.get('status', '')

    robots = get_robots(purpose=purpose, organisation=organisation, building_type=building_type, status=status)
    kpis = get_fleet_kpis()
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
@admin_required
def resolve_log(log_id):
    resolve_maintenance_log(log_id)
    current_app.logger.info(f"Maintenance log {log_id} marked as resolved")
    return redirect(url_for('main.catalogue'))

@main_bp.route('/robots/new', methods=['GET', 'POST'])
@admin_required
def new_robot():
    form = RobotForm()
    locations = get_locations()
    form.location_id.choices = []

    for location in locations:
        form.location_id.choices.append((location["location_id"], f"{location['site_name']} ({location['organisation']})"))

    if form.validate_on_submit():
        try:
            add_robot(form.robot_model.data, form.vendor.data, form.purpose.data, form.serial_number.data, form.location_id.data, form.operational_status.data)
            current_app.logger.info(f"Registered new robot: {form.serial_number.data}")
            flash(f"Robot {form.serial_number.data} Registered.", "success")
            return redirect(url_for("main.catalogue"))
        except sqlite3.IntegrityError:
            current_app.logger.warning(f"Duplicate serial number rejected: {form.serial_number.data}")
            flash("A robot with that serial number already exists.", "danger")
    return render_template('add_robot.html', form=form)
    
@main_bp.route('/robots/<int:robot_id>/delete', methods=['POST'])
@admin_required
def remove_robot(robot_id):
    delete_robot(robot_id)
    current_app.logger.info(f"Deleted robot ID {robot_id}")
    flash("Robot deleted.", "warning")
    return redirect(url_for('main.catalogue'))

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = get_user_by_username(form.username.data)
        if user and check_password_hash(user["password_hash"], form.password.data):
            session["user_id"] = user["user_id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            current_app.logger.info(f"User '{user['username']}' ({user['role']}) logged in")
            flash("Successful login", "success")
            return redirect(url_for("main.catalogue"))
        else:
            current_app.logger.warning(f"Failed login attempt for username: {form.username.data}")
            flash("Invalid username or password", "danger")

    return render_template("login.html", form=form)

@main_bp.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.login"))