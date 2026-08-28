# syntax=docker/dockerfile:1

# --- builder: resolve Python deps into a throwaway prefix -------------------
FROM python:3.9-slim@sha256:2d97f6910b16bd338d3060f261f53f144965f755599aab1acda1e13cf1731b1b AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# --- runtime: system deps + resolved deps, no build toolchain ---------------
FROM python:3.9-slim@sha256:2d97f6910b16bd338d3060f261f53f144965f755599aab1acda1e13cf1731b1b AS runtime

# poppler-utils: required at runtime by pdf2image to rasterize PDF pages
RUN apt-get update \
    && apt-get install -y --no-install-recommends poppler-utils \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /install /usr/local

RUN useradd --create-home --uid 1000 appuser
WORKDIR /app
COPY --chown=appuser:appuser . .
USER appuser

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import socket; socket.create_connection(('localhost', 8000), timeout=3)" || exit 1

CMD ["gunicorn", "--preload", "-b", "0.0.0.0:8000", "-t", "120", "script:app"]
