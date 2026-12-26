from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_predict():
    r = client.post("/predict", json={"text": "I love this product"})
    assert r.status_code == 200
    data = r.json()
    assert "label" in data
    assert "score" in data
    assert 0.0 <= data["score"] <= 1.0
