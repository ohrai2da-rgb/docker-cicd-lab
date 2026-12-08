import pytest

from app import app


@pytest.fixture
def client():
    app.config.update(TESTING=True)

    with app.test_client() as client:
        yield client


def test_index(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Docker + GitHub Actions" in response.data


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_info(client):
    response = client.get("/api/info")
    data = response.get_json()

    assert response.status_code == 200
    assert data["application"] == "docker-cicd-lab"
    assert "version" in data
    assert "hostname" in data


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (10, 20, 30),
        (100, 200, 300),
        (0, 0, 0),
    ]
)
def test_add(client, a, b, expected):
    response = client.get(f"/api/add/{a}/{b}")

    assert response.status_code == 200
    assert response.get_json()["result"] == expected


def test_not_found(client):
    response = client.get("/not-found")

    assert response.status_code == 404
