FROM debian:bookworm-slim

RUN apt-get update && \
    apt-get install -y \
    socat \
    net-tools \
    lsof \
    iproute2 && \
    rm -rf /var/lib/apt/lists/*

COPY hello /app/
WORKDIR /app
RUN chmod +x hello

EXPOSE 5555
CMD ["socat", "-d", "-d", "TCP-LISTEN:5555,reuseaddr,fork", "EXEC:'./hello',pty,stderr"]
