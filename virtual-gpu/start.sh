#!/bin/sh
set -eu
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
x11vnc -display :0 -forever -shared -nopw -rfbport 5900 -listen 127.0.0.1 &
websockify --web=/usr/share/novnc/ 6080 127.0.0.1:5900 &
sleep 2
echo "Virtual display ready. noVNC: http://localhost:6080/vnc.html"
echo "Renderer:"
glxinfo -B 2>/dev/null | grep -E 'OpenGL vendor|OpenGL renderer|OpenGL version' || true
# Optional browser desktop; this is a test environment, not a game server.
if [ "${LAUNCH_BROWSER:-1}" = "1" ]; then
  chromium --no-sandbox --disable-dev-shm-usage --no-first-run --user-data-dir=/tmp/chromium http://example.com >/tmp/chromium.log 2>&1 &
fi
wait
