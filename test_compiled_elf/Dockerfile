FROM debian:bookworm-slim

# Copy your binary
COPY hello /app/hello

# Install exact dependencies (libc6 and dynamic linker)
RUN apt-get update && \
    apt-get install -y --no-install-recommends libc6 && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
CMD ["./hello"]
