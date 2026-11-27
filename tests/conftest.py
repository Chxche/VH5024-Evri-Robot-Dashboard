import pytest
from app import create_app, db

from app.seed import seed_db


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = str(tmp_path / "test_robots.db")
    monkeypatch.setattr(db, "DB_PATH", test_db)
    seed_db()


    app = create_app()
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    return app.test_client()

@pytest.fixture
def admin_client(client):
    client.post("/login", data={"username": "admin", "password":"admin123"})
    return client

@pytest.fixture
def viewer_client(client):
    client.post("/login", data={"username": "viewer", "password":"viewer123"})
    return client