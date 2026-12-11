
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /app/data

ENV DATABASE_PATH=/app/data/wiremit.db

EXPOSE 8000

CMD ["sh", "-c", "python -c 'from app.database import initialize_database; initialize_database()' && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
