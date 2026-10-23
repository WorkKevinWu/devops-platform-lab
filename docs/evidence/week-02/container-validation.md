# Week 2 Container Validation

**Status:** measured  
**Date:** 2026-10-23 (Asia/Taipei)

Validation was run from the repository root, `D:\devops-platform-lab`.

## Tests

Command:

```powershell
make PYTHON=app/.venv/Scripts/python.exe test
```

Actual output:

```text
app/.venv/Scripts/python.exe -m pytest -q app/tests
........                                                                 [100%]
8 passed in 1.20s
```

## Lint

Command:

```powershell
make PYTHON=app/.venv/Scripts/python.exe lint
```

Actual output:

```text
app/.venv/Scripts/python.exe -m ruff check app
All checks passed!
```

## Docker image build

Command:

```powershell
make build
```

Result: exited successfully and created image `devops-platform-api` with image ID `sha256:00b8464188812f3d7092c531fc21fc3536d26eacd751c739973ebf89d679d820`.

## Non-root runtime user

Command:

```powershell
docker run --rm --entrypoint id devops-platform-api
```

Actual output:

```text
uid=10001(app) gid=10001(app) groups=10001(app)
```

## Running API, health, metrics, and logs

The image was started with Docker on host port 18002 and stopped after these checks.

Observed results:

```text
GET /health/ready -> {"status":"ready"}
GET /metrics -> response contained http_requests_total
```

Docker logs included successful HTTP access lines and a JSON request event:

```text
{"event":"http.request.completed","request_id":"26b7c6a3-b55a-4b84-b296-dd8984e811f7","method":"GET","path":"/health/ready","status_code":200,"duration_ms":1.43,"timestamp":"2026-10-23T10:53:44.014781+00:00","level":"INFO"}
```

## Environment note

The initial `make test` and `make lint` attempts using the default `python` command failed because Python was not available under that command in this PowerShell session. After installing `app/requirements-dev.txt` into the existing `app/.venv` and specifying its interpreter with `PYTHON=app/.venv/Scripts/python.exe`, both targets passed.
