FROM python:3.12-slim

LABEL description="Docker GitHub Actions CI/CD Lab"

ARG APP_VERSION=1.0.0

ENV APP_VERSION=${APP_VERSION}
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN groupadd --gid 10001 appgroup && \
    useradd --system \
    --uid 10001 \
    --gid 10001 \
    appuser

COPY --chown=10001:10001 app.py .

USER 10001:10001

EXPOSE 5000

HEALTHCHECK --interval=10s \
            --timeout=3s \
            --start-period=10s \
            --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=2)"

CMD ["gunicorn", \
     "--bind", "0.0.0.0:5000", \
     "--workers", "2", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "app:app"]
