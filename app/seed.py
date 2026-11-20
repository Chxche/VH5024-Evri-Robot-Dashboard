from app.db import init_db, get_db_connection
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
        ("Starship robot", "Starship", "Lastmile", "EVR-RBT-0011", 8, "Charging")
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
        (8, 34.0, 64, 185, 0.0, 78.3)
    ]
    conn.executemany(
        "INSERT INTO operational_metrics (robot_id, battery_pct, completed_jobs, parcels_handled, current_payload_kg, runtime_hours) VALUES (?, ?, ?, ?, ?, ?)",
        operational_metrics
    )

    maintenance_logs = [
        (4, "J. Smith", "Mechanical", "Conveyor belt tension adjustment required on loading arm.", 0),
        (2, "A. Patel", "Battery", "Replaced charging dock contact pins after slow charge alerts.", 1),
        (7, "M. Taylor", "Sensor", "Recalibrated LiDAR obstacle sensor after firmware update.", 1)
    ]
    conn.executemany(
        "INSERT INTO maintenance_logs (robot_id, reported_by, issue_type, description, resolved) VALUES (?, ?, ?, ?, ?)",
        maintenance_logs
    )

    conn.commit()
    conn.close()
    print("Database seeded successfully.")


if __name__ == "__main__":
    seed_db()