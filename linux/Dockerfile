FROM debian:bookworm-slim

# Install base system + tools
RUN apt-get update && \
    apt-get install -y \
    sudo \
    net-tools \
    iproute2 \
    vim \
    gdb \
    strace \
    lsof \
    socat \
    && rm -rf /var/lib/apt/lists/*

# Create user (better than root)
RUN useradd -m linuxuser && \
    echo "linuxuser:password" | chpasswd && \
    usermod -aG sudo linuxuser

# Copy your binary
COPY hello /home/linuxuser/
RUN chmod +x /home/linuxuser/hello

WORKDIR /home/linuxuser
USER linuxuser
EXPOSE 5555

# Drop to shell (interactive)
CMD ["/bin/bash"]
