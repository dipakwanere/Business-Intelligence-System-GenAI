# Use official Python image
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Copy only requirements first (for caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --upgrade pip \
    && pip install -r requirements.txt

# Copy the rest of the code
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Uncomment below to run in Docker
# CMD ["uvicorn", "intelli_ai.api.app:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
