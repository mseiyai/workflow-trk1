FROM python:3.13-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

RUN useradd --create-home --user-group --uid 10001 app

COPY --chown=app:app backend/ ./backend/
COPY --chown=app:app migrations/ ./migrations/
COPY --chown=app:app data/ ./data/
COPY --chown=app:app alembic.ini .

USER app

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "backend.app:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
