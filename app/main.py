import json
import logging
from datetime import datetime, timezone
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, Request
from starlette.responses import Response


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


@app.middleware("http")
async def log_requests(request: Request, call_next) -> Response:
    request_id = str(uuid4())
    started_at = perf_counter()

    try:
        response = await call_next(request)
    except Exception as exc:
        logger.exception(
            {
                "event": "http.request.failed",
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "status_code": 500,
                "duration_ms": round((perf_counter() - started_at) * 1000, 2),
                "exception_type": type(exc).__name__,
            }
        )
        raise

    response.headers["X-Request-ID"] = request_id
    logger.info(
        {
            "event": "http.request.completed",
            "request_id": request_id,
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "duration_ms": round((perf_counter() - started_at) * 1000, 2),
        }
    )
    return response


@app.get("/health/live", tags=["health"])
def live() -> dict[str, str]:
    """Report that the API process is running."""
    return {"status": "alive"}


@app.get("/health/ready", tags=["health"])
def ready() -> dict[str, str]:
    """Report that the API is ready to accept requests."""
    return {"status": "ready"}
