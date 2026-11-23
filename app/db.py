import sqlite3

def get_db_connection():
    conn = sqlite3.connect("evri_robots.db")
    conn.row_factory =sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    conn = get_db_connection()
    with open("app/schema.sql", "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()


def get_robots(purpose="", organisation="",building_type="", status=""):

    conn = get_db_connection()
    query = """
        SELECT r.robot_id, r.robot_model, r.vendor, r.purpose, r.serial_number, r.operational_status,
               l.site_name, l.organisation, l.building_type, l.postcode,
               m.battery_pct, m.completed_jobs, m.parcels_handled, m.current_payload_kg, m.runtime_hours
        FROM robots r

        JOIN locations l ON r.location_id = l.location_id
        JOIN operational_metrics m on r.robot_id = m.robot_id


        WHERE 1=1
    """
    params = []

    if purpose:
        query +=" AND r.purpose = ?"
        params.append(purpose)
    if organisation:
        query +=" AND l.organisation = ?"
        params.append(organisation)
    if building_type:
        query +=" AND l.building_type = ?"
        params.append(building_type)
    if status:
        query +=" AND r.operational_status = ?"
        params.append(status)

    robots = conn.execute(query, params).fetchall()
    conn.close()

    return robots

def get_fleet_kpis():
    conn = get_db_connection()

    query = """
        SELECT COUNT(*) AS total_robots,
        COALESCE(SUM(CASE WHEN r.operational_status = 'Active' THEN 1 ELSE 0 END), 0) AS active_count,
        COALESCE(SUM(m.parcels_handled), 0) AS total_parcels,
        COALESCE(SUM(m.completed_jobs), 0) AS total_completed_jobs
        FROM robots r

        JOIN operational_metrics m on r.robot_id = m.robot_id

    """

    row = conn.execute(query).fetchone()
    conn.close()

    availability_pct = round(row["active_count"] / row["total_robots"] * 100, 1) if row["total_robots"] > 0 else 0.0

    return {
        "total_robots": row["total_robots"], 
        "active_count": row["active_count"],
        "availability_pct": availability_pct,
        "total_parcels": row["total_parcels"],
        "total_completed_jobs": row["total_completed_jobs"]
    }

def get_maintenance_logs_by_robot():
    conn = get_db_connection()
    
    query = """
        SELECT * FROM maintenance_logs ORDER BY created_at DESC
    """

    rows = conn.execute(query).fetchall()
    conn.close()

    logs_by_robot = {}

    for log in rows:
        robot_id = log["robot_id"]

        if robot_id not in logs_by_robot:
            logs_by_robot[robot_id] = []
        logs_by_robot[robot_id].append(log)

    return logs_by_robot

def resolve_maintenance_log(log_id):
    conn = get_db_connection()

    query = """
        UPDATE maintenance_logs SET resolved = 1 WHERE log_id = ?
    
    """
    conn.execute(query, (log_id,)).fetchone()
    conn.commit()
    conn.close()