from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ask_valid_question():
    payload = {
        "question": "What is this?",
        "plan_type": "commercial",
        "state_code": "TX",
    }
    response = client.post("/api/v1/ask", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "commercial" in data["answer"]
    assert len(data["citations"]) >= 1


def test_ask_short_question_fails():
    payload = {"question": "FAIL", "plan_type": "commercial", "state_code": "TX"}
    response = client.post("/api/v1/ask", json=payload)
    assert response.status_code == 422


def test_ask_invalid_plan_type_fails():
    payload = {"question": "This will pass", "plan_type": "gold", "state_code": "TX"}
    response = client.post("/api/v1/ask", json=payload)
    assert response.status_code == 422
