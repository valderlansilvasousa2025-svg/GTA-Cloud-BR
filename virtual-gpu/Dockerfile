FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    xvfb openbox dbus-x11 x11-utils xterm x11-xserver-utils xdotool wmctrl \
    mesa-utils mesa-vulkan-drivers libgl1-mesa-dri \
    ffmpeg ca-certificates fonts-liberation procps curl python3 \
    supertuxkart openttd openttd-opengfx supertux \
    && rm -rf /var/lib/apt/lists/*
COPY virtual-gpu/start.sh /usr/local/bin/start-virtual-gpu
COPY virtual-gpu/game-api.py /usr/local/bin/gta-cloud-game-api.py
COPY index.html /opt/gta-cloud-br/index.html
RUN chmod +x /usr/local/bin/start-virtual-gpu /usr/local/bin/gta-cloud-game-api.py
EXPOSE 8765
CMD ["/usr/local/bin/start-virtual-gpu"]
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 CMD curl -fsS http://127.0.0.1:8765/api/status >/dev/null || exit 1
