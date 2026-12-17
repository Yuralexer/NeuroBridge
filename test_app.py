from app import app


def test_index():
    client = app.test_client()
    response = client.get("/")
    
    assert response.status_code == 200
    assert response.json["name"] == "NeuroBridge"


def test_health():
    client = app.test_client()
    response = client.get("/health")
    
    assert response.status_code == 200
    assert response.json["status"] == "ok"
