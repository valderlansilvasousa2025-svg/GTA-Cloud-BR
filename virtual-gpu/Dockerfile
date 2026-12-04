FROM nvidia/cuda:12.4.1-runtime-debian12
ENV DEBIAN_FRONTEND=noninteractive
ENV NVIDIA_VISIBLE_DEVICES=all
ENV NVIDIA_DRIVER_CAPABILITIES=all
RUN apt-get update && apt-get install -y --no-install-recommends \
    xserver-xorg-core x11-xserver-utils dbus-x11 x11-utils xterm xdotool wmctrl \
    mesa-utils ffmpeg ca-certificates fonts-liberation procps curl python3 \
    supertuxkart openttd openttd-opengfx supertux \
    && rm -rf /var/lib/apt/lists/*
COPY virtual-gpu/start.sh /usr/local/bin/start-virtual-gpu
COPY virtual-gpu/game-api.py /usr/local/bin/gta-cloud-game-api.py
COPY index.html /opt/gta-cloud-br/index.html
RUN chmod +x /usr/local/bin/start-virtual-gpu /usr/local/bin/gta-cloud-game-api.py
EXPOSE 8765
CMD ["/usr/local/bin/start-virtual-gpu"]
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 CMD curl -fsS http://127.0.0.1:8765/api/status | grep -q '"hardware_gpu": true' || exit 1
