import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

import main


class FakeRedis:
    count = 0

    def __init__(self, *args, **kwargs):
        pass

    def incr(self, key):
        if key == "visit_count":
            type(self).count += 1
            return type(self).count
        raise ValueError(f"Unexpected key: {key}")


@pytest.fixture
def client(monkeypatch):
    FakeRedis.count = 0
    monkeypatch.setattr(main.redis, "Redis", FakeRedis)

    with TestClient(main.app) as test_client:
        yield test_client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "project": "ops-ready-platform",
        "message": "Multi-container application is running!",
    }


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_visits_returns_counter(client):
    response = client.get("/api/v1/visits")

    assert response.status_code == 200
    assert response.json() == {"total_visits": 1}


def test_visits_increment(client):
    first = client.get("/api/v1/visits")
    second = client.get("/api/v1/visits")

    assert first.json()["total_visits"] == 1
    assert second.json()["total_visits"] == 2


def test_invalid_endpoint_returns_404(client):
    response = client.get("/invalid-path")

    assert response.status_code == 404
