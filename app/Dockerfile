# Stage 1: Build dependencies and prepare the Python 3.12 runtime
FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2 AS builder

WORKDIR /app

# Create an isolated virtual environment for your app dependencies
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir --requirement requirements.txt

# Stage 2: Distroless runtime (no apt, bash, curl, or OS package manager)
FROM gcr.io/distroless/cc-debian12@ssha256:e5d81ddde149641e2a9ba55be4545bc125c67de07508b03ba4c22e6eb0ded5aa
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:/usr/local/bin:$PATH" \
    LD_LIBRARY_PATH="/usr/local/lib"

# Copy Python 3.12 interpreter, standard library, and shared libraries from builder
COPY --from=builder /usr/local/bin/python3* /usr/local/bin/
COPY --from=builder /usr/local/lib/libpython3.12* /usr/local/lib/
COPY --from=builder /usr/local/lib/python3.12 /usr/local/lib/python3.12

# Copy your installed packages and application code
COPY --from=builder /opt/venv /opt/venv
WORKDIR /app
COPY --chown=10001:10001 main.py ./main.py

# Run as your non-root UID/GID (distroless has no useradd, so numeric IDs are required)
USER 10001:10001
EXPOSE 8000

ENTRYPOINT ["/opt/venv/bin/python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
