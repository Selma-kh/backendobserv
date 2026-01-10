#!/bin/sh
#? This means every time the container starts, it checks and applies migrations before launching your app.

# Apply all migration scripts to the database
alembic upgrade head

# Run the application
uvicorn main:app --host 0.0.0.0 --port 8000 --reaload
