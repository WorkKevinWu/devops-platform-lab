from fastapi import FastAPI

app = FastAPI(
    title="Local DevOps Portfolio API",
    version="0.1.0",
    description="Sample service for the local-first DevOps platform portfolio.",
)


@app.get("/health/live", tags=["health"])
def live() -> dict[str, str]:
    """Report that the API process is running."""
    return {"status": "alive"}


@app.get("/health/ready", tags=["health"])
def ready() -> dict[str, str]:
    """Report that the API is ready to accept requests."""
    return {"status": "ready"}
