#!/bin/sh
set -eu

: "${VNC_PASSWORD:?VNC_PASSWORD is required}"
# Classic VNC authentication uses only the first 8 characters.
VNC_PASSWORD="$(printf "%.8s" "$VNC_PASSWORD")"

export DISPLAY=:0
export LIBGL_ALWAYS_SOFTWARE=1
export GALLIUM_DRIVER=llvmpipe
export MESA_LOADER_DRIVER_OVERRIDE=llvmpipe
export XDG_RUNTIME_DIR=/tmp/runtime
mkdir -p "$XDG_RUNTIME_DIR"
chmod 700 "$XDG_RUNTIME_DIR"

# Start a visible X desktop and wait until the display is actually ready.
Xvfb :0 -screen 0 1280x720x24 +extension GLX +render -noreset >/tmp/xvfb.log 2>&1 &
for i in $(seq 1 30); do
  if xdpyinfo -display :0 >/dev/null 2>&1; then break; fi
  sleep 1
done
xdpyinfo -display :0 >/dev/null 2>&1 || { echo "Xvfb failed to start"; cat /tmp/xvfb.log; exit 1; }

openbox >/tmp/openbox.log 2>&1 &
xsetroot -solid '#101923' || true
x11vnc -display :0 -forever -shared -passwd "$VNC_PASSWORD" -rfbport 5900 -listen 127.0.0.1 >/tmp/x11vnc.log 2>&1 &
websockify --web=/usr/share/novnc/ 6080 127.0.0.1:5900 >/tmp/websockify.log 2>&1 &

# Start the allow-listed local API used by the dashboard game buttons.
python3 /usr/local/bin/gta-cloud-game-api.py >/tmp/game-api.log 2>&1 &

# Open the actual GTA CLOUD BR dashboard instead of an empty about:blank window.
if [ "${LAUNCH_BROWSER:-1}" = "1" ]; then
  for i in $(seq 1 15); do
    if chromium --no-sandbox --disable-dev-shm-usage --disable-gpu --no-first-run \
      --no-default-browser-check --disable-session-crashed-bubble \
      --user-data-dir=/tmp/chromium --kiosk file:///opt/gta-cloud-br/index.html \
      >/tmp/chromium.log 2>&1; then
      break
    fi
    sleep 2
  done
fi

echo "GTA CLOUD BR desktop ready: 1280x720, noVNC port 6080."
wait
