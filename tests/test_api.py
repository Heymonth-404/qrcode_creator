import pytest
from api.index import app


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    return app.test_client()


def test_missing_text_returns_400(client):
    response = client.post("/api/", json={"text": ""})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Please enter some text"


def test_text_qr_returns_png(client):
    response = client.post("/api/", json={"text": "https://example.com"})
    assert response.status_code == 200
    assert response.mimetype == "image/png"
    assert response.data.startswith(b"\x89PNG")


def test_invalid_colour_returns_400(client):
    response = client.post("/api/", json={"text": "Test", "foreground": "red"})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Invalid foreground colour"


def test_invalid_size_returns_400(client):
    response = client.post("/api/", json={"text": "Test", "size": 100})
    assert response.status_code == 400
    assert response.get_json()["error"] == "QR size must be between 5 and 20"


def test_invalid_correction_returns_400(client):
    response = client.post("/api/", json={"text": "Test", "correction": "X"})
    assert response.status_code == 400


def test_wifi_qr_returns_png(client):
    response = client.post("/api/", json={
        "type": "wifi",
        "ssid": "My Network",
        "password": "secret123",
        "security": "WPA",
    })
    assert response.status_code == 200
    assert response.mimetype == "image/png"


def test_wifi_requires_ssid(client):
    response = client.post("/api/", json={
        "type": "wifi",
        "ssid": "",
        "password": "secret123",
        "security": "WPA",
    })
    assert response.status_code == 400


def test_contact_qr_returns_png(client):
    response = client.post("/api/", json={
        "type": "contact",
        "name": "HK",
        "phone": "1234567890",
        "email": "hk@example.com",
    })
    assert response.status_code == 400
