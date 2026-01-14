from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/api/")
    assert response.status_code == 200
    data = response.json()
    assert "project" in data
    assert "endpoints" in data

def test_get_weather_with_pagination():
    response = client.get("/api/weather?limit=5&offset=0")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) <= 5

    if len(data) > 0:
        record = data[0]
        assert "station_id" in record
        assert "observation_date" in record

def test_get_weather_stats():
    response = client.get("/api/weather/stats?limit=5")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)

    if len(data) > 0:
        record = data[0]
        assert "station_id" in record
        assert "year" in record
        assert "avg_max_temp_c" in record