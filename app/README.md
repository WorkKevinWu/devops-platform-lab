# Sample API

A small FastAPI service for the local-first DevOps portfolio.

## Prerequisite

Install Python 3.12 or newer and make the python command available in your shell.

## Run locally

From this directory, create and activate a virtual environment, then install the runtime dependencies:

    python -m venv .venv
    source .venv/Scripts/activate
    python -m pip install -r requirements.txt
    python -m uvicorn main:app --reload

The API listens on http://127.0.0.1:8000. Health checks:

- GET /health/live — the process is running.
- GET /health/ready — the service is ready to accept requests.
- GET /metrics — Prometheus counters for total requests (`http_requests_total`) and failed requests (`http_request_errors_total`), labeled by method, path, and status code.

Each request produces one JSON log line with a timestamp, request ID, method, path, status code, and duration. Query strings and headers are not logged. The response includes the same request ID in the X-Request-ID header. Scrapes of `/metrics` are not logged or counted, so Prometheus polling does not inflate request totals.

There are no external dependencies yet, so both health checks currently return success whenever the app is running. Readiness should gain dependency checks if the service later depends on a database or another service.

## Run tests

Install the development dependencies and run pytest. In Git Bash, use the virtual-environment executable:

    ./.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
    ./.venv/Scripts/python.exe -m pytest -q
