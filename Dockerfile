FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY portainer_to_k8s.py .
COPY portainer_tui.py .
COPY config.py .

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Default to TUI mode
ENTRYPOINT ["python3", "portainer_tui.py"]
