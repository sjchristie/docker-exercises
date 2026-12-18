FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    SERVICE_NAME=ops-heartbeat \
    STATUS_MESSAGE="All systems nominal" \
    PORT=8000

WORKDIR /app
COPY app.py .

EXPOSE 8000
CMD ["python", "app.py"]
