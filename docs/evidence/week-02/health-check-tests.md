# FastAPI health endpoint checks

- Status: measured
- Date: 2026-10-16
- Command: ./.venv/Scripts/python.exe -m pytest -q (run from app/)
- Latest result: 2 passed in 0.80 seconds, no warnings.

The tests check that both live and ready endpoints return HTTP 200 with their expected JSON status.

## Earlier run

The first run passed both tests but emitted a StarletteDeprecationWarning because the test client was using httpx. The dev dependencies were updated to use httpx2 as Starlette recommends. The latest run above passed without that warning.
