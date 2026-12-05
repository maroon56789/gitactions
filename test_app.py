"""
Unit tests for app.py - run with:  pytest
"""

from app import app, get_health_status, get_system_info


# get_health_status


def test_health_status_chill():
    assert get_health_status(20) == "CHILL"


def test_health_status_working_hard():
    assert get_health_status(65) == "WORKING HARD"


def test_health_status_on_fire():
    assert get_health_status(95) == "ON FIRE"


# get_system_info


def test_system_info_private():
    info = get_system_info(private=True)
    assert info["status"] == "HIDDEN"
    assert "cpu_percent" not in info
    assert "memory_percent" not in info


def test_system_info_public():
    info = get_system_info(private=False)
    assert "cpu_percent" in info
    assert "memory_percent" in info
    assert "status" in info


# Flask routes (test client - no real server needed)

def test_home_route():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_status_route_private():
    client = app.test_client()
    response = client.get("/status?private=true")
    assert response.status_code == 200
    assert response.get_json()["status"] == "HIDDEN"
