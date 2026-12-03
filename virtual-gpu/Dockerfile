FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    xvfb x11vnc novnc websockify openbox dbus-x11 x11-utils xterm x11-xserver-utils \
    mesa-utils mesa-vulkan-drivers libgl1-mesa-dri \
    chromium ca-certificates fonts-liberation procps curl python3 \\
    supertuxkart openttd openttd-opengfx supertux \\
    && rm -rf /var/lib/apt/lists/*
COPY virtual-gpu/start.sh /usr/local/bin/start-virtual-gpu
COPY virtual-gpu/game-api.py /usr/local/bin/gta-cloud-game-api.py
COPY index.html /opt/gta-cloud-br/index.html
COPY demo.html /opt/gta-cloud-br/demo.html
RUN chmod +x /usr/local/bin/start-virtual-gpu /usr/local/bin/gta-cloud-game-api.py
EXPOSE 6080
CMD ["/usr/local/bin/start-virtual-gpu"]

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 CMD curl -fsS http://127.0.0.1:6080/vnc.html >/dev/null || exit 1
