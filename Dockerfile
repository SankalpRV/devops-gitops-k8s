FROM python:3.10-slim

# Prevent Python from buffering logs (ensures logs appear instantly in Kubernetes)
ENV PYTHONUNBUFFERED=1

# Create an unprivileged non-root user for security
RUN useradd -u 10001 --create-home --shell /bin/bash appuser

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code and frontend templates
COPY app.py .
COPY templates/ templates/

# Change ownership of the /app directory to the non-root user
RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8080

CMD ["python", "app.py"]
