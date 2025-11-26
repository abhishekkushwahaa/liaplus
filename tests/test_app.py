import json
from app import app

def chat_endpoint():
    client = app.test_client()

    response = client.post("/chat", json={
        "message": "Hello",
        "final_call": False
    })

    assert response.status_code == 200
    data = response.get_json()
    assert "response" in data
    assert "full_history" in data


def chat_analysis():
    client = app.test_client()

    client.post("/chat", json={"message": "Hi", "final_call": False})
    client.post("/chat", json={"message": "Track my order 1234", "final_call": False})

    response = client.post("/chat", json={
        "message": "analysis now",
        "final_call": True
    })

    data = response.get_json()
    assert "summary" in data
    assert "intent_counts" in data
    assert "sentiment_trend" in data