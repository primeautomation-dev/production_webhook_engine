def test_health_check(client):
    response = client.get("/admin/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_webhook_missing_idempotency_key(client):
    response = client.post("/webhooks/", json={"foo": "bar"})
    assert response.status_code == 400
    assert "Missing Idempotency-Key" in response.text


def test_webhook_accepts_with_idempotency_key(client):
    headers = {"Idempotency-Key": "test-key-123"}
    payload = {"source": "test", "payload": {"a": 1}}

    response = client.post("/webhooks/", json=payload, headers=headers)

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "accepted"
    assert body["idempotency_key"] == "test-key-123"
