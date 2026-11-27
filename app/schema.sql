CREATE TABLE IF NOT EXISTS locations (
    location_id INTEGER PRIMARY KEY,
    site_name TEXT NOT NULL,
    organisation TEXT NOT NULL,
    building_type TEXT NOT NULL,
    postcode TEXT(8) NOT NULL
);

CREATE TABLE IF NOT EXISTS robots (
    robot_id INTEGER PRIMARY KEY,
    robot_model TEXT NOT NULL,
    vendor TEXT NOT NULL,
    purpose TEXT NOT NULL,
    serial_number TEXT(11) NOT NULL UNIQUE,
    location_id INTEGER NOT NULL,
    operational_status TEXT NOT NULL,
    FOREIGN KEY (location_id) REFERENCES locations(location_id)
);

CREATE TABLE IF NOT EXISTS maintenance_logs (
    log_id INTEGER PRIMARY KEY,
    robot_id INTEGER NOT NULL,
    reported_by TEXT NOT NULL,
    issue_type TEXT NOT NULL,
    description TEXT NOT NULL,
    resolved BOOLEAN NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (robot_id) REFERENCES robots(robot_id)
);

CREATE TABLE IF NOT EXISTS operational_metrics (
    metric_id INTEGER PRIMARY KEY,
    robot_id INTEGER NOT NULL UNIQUE,
    battery_pct REAL NOT NULL,
    completed_jobs INTEGER NOT NULL,
    parcels_handled INTEGER NOT NULL,
    current_payload_kg REAL NOT NULL,
    runtime_hours REAL NOT NULL,
    last_updated TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (robot_id) REFERENCES robots(robot_id)
);

CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'viewer'
);