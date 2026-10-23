import re

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def _counter_value(body: str, name: str, labels: dict[str, str]) -> float:
    label_pattern = ",".join(
        f'{key}="{re.escape(value)}"' for key, value in labels.items()
    )
    pattern = (
        r"^"
        + re.escape(name)
        + r"\{"
        + label_pattern
        + r"\} "
        + r"(\d+(?:\.\d+)?)$"
    )
    match = re.search(pattern, body, re.MULTILINE)
    if match is None:
        return 0.0
    return float(match.group(1))


def test_metrics_endpoint_exposes_prometheus_text() -> None:
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "text/plain" in response.headers["content-type"]
    assert "http_requests_total" in response.text
    assert "http_request_errors_total" in response.text


def test_successful_request_increments_request_counter() -> None:
    labels = {"method": "GET", "path": "/health/live", "status_code": "200"}
    before = _counter_value(client.get("/metrics").text, "http_requests_total", labels)

    client.get("/health/live")

    after = _counter_value(client.get("/metrics").text, "http_requests_total", labels)
    assert after == before + 1


def test_client_error_increments_error_counter() -> None:
    labels = {"method": "GET", "path": "/does-not-exist", "status_code": "404"}
    before_requests = _counter_value(
        client.get("/metrics").text, "http_requests_total", labels
    )
    before_errors = _counter_value(
        client.get("/metrics").text, "http_request_errors_total", labels
    )

    response = client.get("/does-not-exist")

    assert response.status_code == 404
    body = client.get("/metrics").text
    assert _counter_value(body, "http_requests_total", labels) == before_requests + 1
    assert _counter_value(body, "http_request_errors_total", labels) == before_errors + 1
