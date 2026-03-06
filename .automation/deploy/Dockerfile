FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*

RUN useradd -m appuser

WORKDIR /app

COPY .. /app/

RUN chown -R appuser:appuser /app

USER appuser

CMD ["python", ".automation/watcher.py"]
