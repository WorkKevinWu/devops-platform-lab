import json
import logging

from fastapi.testclient import TestClient
from main import JsonLogFormatter, app, logger

client = TestClient(app)


def test_live_health_returns_alive() -> None:
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "alive"}


def test_ready_health_returns_ready() -> None:
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_request_includes_request_id() -> None:
    response = client.get("/health/live")

    assert response.headers["x-request-id"]


def test_json_log_formatter_outputs_structured_fields() -> None:
    record = logging.makeLogRecord(
        {
            "name": "portfolio.api",
            "levelno": logging.INFO,
            "levelname": "INFO",
            "msg": {
                "event": "http.request.completed",
                "method": "GET",
                "path": "/health/live",
                "status_code": 200,
            },
            "args": (),
        }
    )

    formatted = JsonLogFormatter().format(record)
    payload = json.loads(formatted)

    assert payload["event"] == "http.request.completed"
    assert payload["method"] == "GET"
    assert payload["path"] == "/health/live"
    assert payload["status_code"] == 200
    assert payload["level"] == "INFO"
    assert payload["timestamp"]


def test_request_emits_structured_log() -> None:
    formatted_records: list[str] = []

    class CaptureHandler(logging.Handler):
        def emit(self, record: logging.LogRecord) -> None:
            formatted_records.append(self.format(record))

    handler = CaptureHandler()
    handler.setFormatter(JsonLogFormatter())
    logger.addHandler(handler)
    try:
        client.get("/health/live")
    finally:
        logger.removeHandler(handler)

    payload = json.loads(formatted_records[-1])
    assert payload["event"] == "http.request.completed"
    assert payload["method"] == "GET"
    assert payload["path"] == "/health/live"
    assert payload["status_code"] == 200
    assert payload["request_id"]
    assert payload["duration_ms"] >= 0


def test_ci_rejection_demo():
    assert 1 == 2, "Intentional failure to demonstrate required status check"