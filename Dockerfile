FROM python:3.11-slim

WORKDIR /app

COPY . .

# Install curl for healthcheck use
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

RUN pip install -r requirements.txt

RUN chmod +x scripts/entrypoint.sh

# ENTRYPOINT ["./scripts/entrypoint.sh"]
ENTRYPOINT ["sh", "-c", "alembic upgrade head && python run.py"]
