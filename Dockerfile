
# Stage 1: Builder
FROM python:3.12-slim AS builder

WORKDIR /app

# Create a virtual environment
RUN python -m venv /opt/venv

# Make virtual environment available
ENV PATH="/opt/venv/bin:$PATH"

# Copy dependencies
COPY requirements.txt .

# Install application dependencies
RUN pip install --no-cache-dir -r requirements.txt


# Stage 2: Runtime
FROM python:3.12-slim AS runtime

WORKDIR /app

# Copy installed dependencies from builder
COPY --from=builder /opt/venv /opt/venv

# Use the copied virtual environment
ENV PATH="/opt/venv/bin:$PATH"

# Copy application code
COPY app.py .

# Document application port
EXPOSE 8000

# Start application
CMD ["python", "app.py"]
