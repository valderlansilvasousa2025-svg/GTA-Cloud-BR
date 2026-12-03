FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    xvfb x11vnc novnc websockify openbox dbus-x11 \
    mesa-utils mesa-vulkan-drivers libgl1-mesa-dri \
    chromium ca-certificates fonts-liberation procps curl \
    && rm -rf /var/lib/apt/lists/*
COPY start.sh /usr/local/bin/start-virtual-gpu
RUN chmod +x /usr/local/bin/start-virtual-gpu
EXPOSE 6080
CMD ["/usr/local/bin/start-virtual-gpu"]

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 CMD curl -fsS http://127.0.0.1:6080/vnc.html >/dev/null || exit 1
