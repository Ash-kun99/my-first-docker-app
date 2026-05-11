# Base image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy your app into the container
COPY app.py .

# What to run when container starts
CMD ["python", "app.py"]
