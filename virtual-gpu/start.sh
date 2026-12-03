#!/bin/sh
set -eu

: "${VNC_PASSWORD:?VNC_PASSWORD is required}"
if [ "${#VNC_PASSWORD}" -lt 8 ]; then
  echo "VNC_PASSWORD must contain at least 8 characters." >&2
  exit 1
fi
# Classic VNC authentication uses only the first 8 characters.
VNC_PASSWORD="$(printf "%.8s" "$VNC_PASSWORD")"

export DISPLAY=:0
export LIBGL_ALWAYS_SOFTWARE=1
export GALLIUM_DRIVER=llvmpipe
export MESA_LOADER_DRIVER_OVERRIDE=llvmpipe
export XDG_RUNTIME_DIR=/tmp/runtime
mkdir -p "$XDG_RUNTIME_DIR"
chmod 700 "$XDG_RUNTIME_DIR"

Xvfb :0 -screen 0 1280x720x24 +extension GLX +render -noreset &
sleep 2
openbox &
x11vnc -display :0 -forever -shared -passwd "$VNC_PASSWORD" -rfbport 5900 -listen 127.0.0.1 &
websockify --web=/usr/share/novnc/ 6080 127.0.0.1:5900 &
sleep 2

echo "GTA CLOUD BR desktop is ready on container port 6080."
echo "Renderer check:"
glxinfo -B 2>/dev/null | grep -E 'OpenGL vendor|OpenGL renderer|OpenGL version' || true

if [ "${LAUNCH_BROWSER:-1}" = "1" ]; then
  chromium --no-sandbox --disable-dev-shm-usage --no-first-run --user-data-dir=/tmp/chromium about:blank >/tmp/chromium.log 2>&1 &
fi
wait
