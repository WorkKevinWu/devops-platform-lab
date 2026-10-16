# FastAPI health endpoint checks

- Status: measured
- Date: 2026-10-16
- Command: ./.venv/Scripts/python.exe -m pytest -q (run from app/)
- Result: 2 passed, 1 warning, exit code 0.
- Coverage: live and ready health endpoints returned HTTP 200 with their expected JSON status.

The run emitted a StarletteDeprecationWarning: its test client reports that using httpx is deprecated and suggests installing httpx2. The warning did not fail either test; dependency compatibility should be reviewed before treating the test output as warning-free.
