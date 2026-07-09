# Harness Docker image
# Redis + rq worker for the nullbreak compute queue

FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    redis-server \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    redis \
    rq \
    numpy

WORKDIR /app
COPY . /app

# Start redis + rq worker
CMD ["sh", "-c", "redis-server --daemonize yes && rq worker nullbreak"]
