import json
import logging
from datetime import datetime, timezone
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, Request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest
from starlette.responses import Response

http_requests_total = Counter(
    "http_requests_total",
    "Total HTTP requests handled by the API.",
    ["method", "path", "status_code"],
)
http_request_errors_total = Counter(
    "http_request_errors_total",
    "HTTP requests that failed with a 4xx/5xx status or an unhandled exception.",
    ["method", "path", "status_code"],
)

METRICS_PATH = "/metrics"


class JsonLogFormatter(logging.Formatter):
    """Format request events as one JSON object per log line."""

    def format(self, record: logging.LogRecord) -> str:
        if isinstance(record.msg, dict):
            payload = dict(record.msg)
        else:
            payload = {"message": record.getMessage()}

        payload["timestamp"] = datetime.fromtimestamp(
            record.created, tz=timezone.utc
        ).isoformat()
        payload["level"] = record.levelname
        return json.dumps(payload, separators=(",", ":"), default=str)


logger = logging.getLogger("portfolio.api")
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonLogFormatter())
    logger.addHandler(handler)
logger.propagate = False


app = FastAPI(
    title="Local DevOps Portfolio API",
    version="0.1.0",
    description="Sample service for the local-first DevOps platform portfolio.",
)


def _record_http_metrics(method: str, path: str, status_code: int) -> None:
    status = str(status_code)
    http_requests_total.labels(
        method=method, path=path, status_code=status
    ).inc()
    if status_code >= 400:
        http_request_errors_total.labels(
            method=method, path=path, status_code=status
        ).inc()


@app.middleware("http")
async def log_requests(request: Request, call_next) -> Response:
    request_id = str(uuid4())
    started_at = perf_counter()
    path = request.url.path

    try:
        response = await call_next(request)
    except Exception as exc:
        if path != METRICS_PATH:
            _record_http_metrics(request.method, path, 500)
            logger.exception(
                {
                    "event": "http.request.failed",
                    "request_id": request_id,
                    "method": request.method,
                    "path": path,
                    "status_code": 500,
                    "duration_ms": round((perf_counter() - started_at) * 1000, 2),
                    "exception_type": type(exc).__name__,
                }
            )
        raise

    if path != METRICS_PATH:
        _record_http_metrics(request.method, path, response.status_code)
        response.headers["X-Request-ID"] = request_id
        logger.info(
            {
                "event": "http.request.completed",
                "request_id": request_id,
                "method": request.method,
                "path": path,
                "status_code": response.status_code,
                "duration_ms": round((perf_counter() - started_at) * 1000, 2),
            }
        )
    return response


@app.get("/metrics", tags=["observability"])
def metrics() -> Response:
    """Expose Prometheus request and error counters."""
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.get("/health/live", tags=["health"])
def live() -> dict[str, str]:
    """Report that the API process is running."""
    return {"status": "alive"}


@app.get("/health/ready", tags=["health"])
def ready() -> dict[str, str]:
    """Report that the API is ready to accept requests."""
    return {"status": "ready"}
