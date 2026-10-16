# FastAPI health and request logging checks

- Status: measured
- Date: 2026-10-16
- Command: ./.venv/Scripts/python.exe -m pytest -q (run from app/)
- Latest result: 5 passed in 0.84 seconds, no warnings.

The suite checks both health responses, the request ID response header, JSON log formatting, and that a real request emits structured fields including method, path, status, request ID, and duration.

## Earlier run

The first run passed the original two health tests but emitted a StarletteDeprecationWarning because the test client was using httpx. The development dependencies were changed to httpx2 as Starlette recommends; later runs passed without that warning.
