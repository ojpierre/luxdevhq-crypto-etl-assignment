# Use a slim, official Python image to keep the Docker image size small
FROM python:3.12-slim

# Set our working directory inside the container
WORKDIR /app

# Copy and install dependencies first (Docker caches this layer for faster rebuilds)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all our source code into the container
COPY . .

# This is the command that runs when someone does: docker run <image> --symbol BTCUSDT
ENTRYPOINT ["python", "main.py"]
