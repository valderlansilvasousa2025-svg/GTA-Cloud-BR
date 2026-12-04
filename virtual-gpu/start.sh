#!/bin/sh
set -eu
export DISPLAY=:0
export LIBGL_ALWAYS_SOFTWARE=1
export GALLIUM_DRIVER=llvmpipe
export MESA_LOADER_DRIVER_OVERRIDE=llvmpipe
export XDG_RUNTIME_DIR=/tmp/runtime
mkdir -p "$XDG_RUNTIME_DIR" /opt/gta-cloud-br
chmod 700 "$XDG_RUNTIME_DIR"

Xvfb :0 -screen 0 1280x720x24 +extension GLX +render -noreset >/tmp/xvfb.log 2>&1 &
for i in $(seq 1 30); do
  if xdpyinfo -display :0 >/dev/null 2>&1; then break; fi
  sleep 1
done
xdpyinfo -display :0 >/dev/null 2>&1 || { echo "Xvfb failed to start"; cat /tmp/xvfb.log; exit 1; }
openbox >/tmp/openbox.log 2>&1 &
xsetroot -solid '#101923' || true

python3 /usr/local/bin/gta-cloud-game-api.py >/tmp/game-api.log 2>&1 &
for i in $(seq 1 20); do
  if curl -fsS http://127.0.0.1:8765/api/status >/dev/null 2>&1; then break; fi
  sleep 1
done
curl -fsS http://127.0.0.1:8765/api/status >/dev/null || { cat /tmp/game-api.log; exit 1; }
echo "GTA CLOUD BR player ready on port 8765 (MJPEG stream + mobile touch controls; no VNC/noVNC)."
wait
