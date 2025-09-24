# code/deployment/api/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# System deps (optional, but good practice)
RUN pip install --no-cache-dir --upgrade pip

# Install only API deps
COPY code/deployment/api/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy API code
COPY code/deployment/api /app

# Copy model into the image (or mount via volume in compose)
COPY models /app/models

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]