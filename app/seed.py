from app.db import init_db, get_db_connection
from werkzeug.security import generate_password_hash

def seed_db():
    init_db()
    conn = get_db_connection()
    if conn.execute("SELECT COUNT(*) FROM locations").fetchone()[0] > 0:
        print("Database already seeded.")
        conn.close()
        return
    locations = [
        ("Barnsley Innovation Office", "Evri", "Office", "S75 2RX"),
        ("NRC", "Evri", "Hub", "CV21 1QL"),
        ("Barnsley Hub", "Evri", "Hub", "S74 0FN"),
        ("Rugby Hub", "Evri", "Hub", "CV23 0XE"),
        ("Warrington Omega Hub", "Evri", "Hub", "WA5 4AH"),
        ("Runcorn Depot", "DHL", "Depot", "WA7 1SE"),
        ("Normanton Depot", "Evri", "Depot", "WF10 5QS"),
        ("Selby DU", "Evri", "DU", "YO8 8LZ")
    ]
    conn.executemany(
        "INSERT INTO locations (site_name, organisation, building_type, postcode) VALUES (?, ?, ?, ?)",
        locations
    )

    robots = [
        ("Delivers Robot", "Delivers.AI", "Lastmile", "EVR-RBT-001", 1, "Active"),
        ("Delivers Robot", "Delivers.AI", "Lastmile", "EVR-RBT-002", 1, "Active"),
        ("Iris", "Refined Robotics", "Lastmile", "EVR-RBT-003", 1, "Charging"),
        ("Sorting Arm", "Flink", "Sorting", "EVR-RBT-004", 2, "Active"),
        ("Sorting Arm", "Flink", "Sorting", "EVR-RBT-005", 2, "Active"),
        ("Sorting Arm", "Flink", "Sorting", "EVR-RBT-006", 2, "Active"),
        ("Trailer Filling", "LogiBot", "Transport", "EVR-RBT-007", 3, "Maintenance"),
        ("AGV", "Translift Group", "Transport", "EVR-RBT-008", 4, "Active"),
        ("AGV", "Translift Group", "Transport", "EVR-RBT-009", 4, "Active"),
        ("Parcel Sorter Arm", "Flink", "Sorting", "EVR-RBT-010", 8, "Active"),
        ("Depot Mover", "Fetch Robotics", "Transport", "DHL-RBT-001", 6, "Active"),
        ("Starship robot", "Starship", "Lastmile", "EVR-RBT-011", 8, "Charging")
    ]
    conn.executemany(
        "INSERT INTO robots (robot_model, vendor, purpose, serial_number, location_id, operational_status) VALUES (?, ?, ?, ?, ?, ?)",
        robots
    )

    operational_metrics = [
        (1, 88.0, 142, 410, 12.5, 184.2),
        (2, 42.0, 98, 295, 0.0, 126.5),
        (3, 100.0, 1250, 8420, 4.2, 612.0),
        (4, 65.0, 310, 1950, 0.0, 405.8),
        (5, 91.0, 520, 3120, 145.0, 310.4),
        (6, 100.0, 980, 6540, 3.8, 520.0),
        (7, 79.5, 430, 2780, 82.0, 290.1),
        (8, 34.0, 64, 185, 0.0, 78.3),
        (9, 86.5, 415, 2490, 110.0, 275.6),
        (10, 97.0, 870, 5810, 5.1, 488.4),
        (11, 74.0, 390, 2240, 68.5, 241.0),
        (12, 29.5, 52, 140, 0.0, 64.8)
    ]
    conn.executemany(
        "INSERT INTO operational_metrics (robot_id, battery_pct, completed_jobs, parcels_handled, current_payload_kg, runtime_hours) VALUES (?, ?, ?, ?, ?, ?)",
        operational_metrics
    )

    maintenance_logs = [
        (7, "J. Smith", "Mechanical", "Conveyor belt tension adjustment required on loading arm.", 0, "2026-11-22 14:20:00"),
        (7, "R. Davies", "Hydraulic", "Replaced worn pressure seal on rear lift actuator.", 1, "2026-11-14 09:45:00"),
        (7, "J. Smith", "Calibration", "Completed scheduled 400-hour alignment inspection.", 1, "2026-11-02 11:10:00"),
        (3, "A. Patel", "Battery", "Charging dock contact pins showing intermittent voltage drop.", 0, "2026-11-21 16:05:00"),
        (3, "A. Patel", "Firmware", "Updated navigation controller to v2.4.1.", 1, "2026-11-08 10:30:00"),
        (2, "M. Taylor", "Sensor", "Cleaned front LiDAR lens after dust obstruction warning.", 1, "2026-11-19 08:15:00"),
        (4, "L. Chen", "Mechanical", "Lubricated primary gripper joint during routine check.", 1, "2026-11-15 13:50:00"),
        (11, "M. Taylor", "Sensor", "Recalibrated obstacle avoidance sensor after firmware update.", 1, "2026-11-17 15:40:00")
    ]

    conn.executemany(
        "INSERT INTO maintenance_logs (robot_id, reported_by, issue_type, description, resolved, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        maintenance_logs
    )

    users = [
        ("admin", generate_password_hash("admin123"), "admin"),
        ("viewer", generate_password_hash("viewer123"), "viewer")
    ]

    conn.executemany(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", users)
    conn.commit()
    conn.close()
    print("Database seeded successfully.")


if __name__ == "__main__":
    seed_db()