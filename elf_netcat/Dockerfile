FROM debian:bookworm-slim

# Install dependencies + netcat
RUN apt-get update && \
    apt-get install -y --no-install-recommends libc6 netcat-traditional && \
    rm -rf /var/lib/apt/lists/*

COPY hello /app/
WORKDIR /app

# Run on port 4444 with netcat
CMD ["sh", "-c", "nc -lvnp 4444 -e ./hello"]
