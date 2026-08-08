# Use a lightweight Python base image
FROM python:3.13-slim

# Prevent Python from creating .pyc files
# and ensure logs are shown immediately
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set application working directory
WORKDIR /app

# Copy dependency file first
# This allows Docker to cache the dependency layer
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY app ./app

# Copy tests
COPY tests ./tests

# Document the port used by the application
EXPOSE 8001

# Start FastAPI application with Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]