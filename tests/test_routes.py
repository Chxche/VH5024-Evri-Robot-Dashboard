from ssl import Purpose
import pytest


def test_dashboard_loads(admin_client):
    response = admin_client.get("/dashboard")

    assert response.status_code == 200
    assert b"12" in response.data

def test_catalogue_filter_dhl(admin_client):
    response = admin_client.get("/?organisation=DHL")

    assert response.status_code == 200
    assert b"DHL-RBT-001" in response.data
    assert b"EVR-RBT-001" not in response.data

def test_404_page(client):
    response = client.get("/404error")

    assert response.status_code == 404

def test_add_robot(admin_client):
    response = admin_client.post("/robots/new", data={
        "robot_model":"Spark Cleaner", "vendor": "Spark Epos", "purpose":"Cleaning", "serial_number":"TST-RBT-001", "location_id":"3", "operational_status": "Active"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"TST-RBT-001" in response.data

def test_delete_robot(admin_client):
    response = admin_client.post("/robots/1/delete", follow_redirects=True)

    assert response.status_code == 200
    assert b"EVR-RBT-001" not in response.data

def test_duplicate_serial_rejected(admin_client):
    response = admin_client.post("/robots/new", data={
        "robot_model":"Spark Cleaner", "vendor": "Spark Epos", "purpose":"Cleaning", "serial_number":"EVR-RBT-001", "location_id":"3", "operational_status": "Active"
    }, follow_redirects=True)

    assert b"already exists" in response.data

def test_unauthenticated_redirects_to_login(client):
    response = client.get("/")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]

def test_viewer_cannot_delete_robot(viewer_client):
    response = viewer_client.post("/robots/1/delete", follow_redirects=True)
    assert b"Admin permissions required" in response.data
    assert b"EVR-RBT-001" in response.data