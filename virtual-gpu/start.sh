#!/bin/sh
set -eu
export DISPLAY=:0
export NVIDIA_VISIBLE_DEVICES=${NVIDIA_VISIBLE_DEVICES:-all}
export NVIDIA_DRIVER_CAPABILITIES=${NVIDIA_DRIVER_CAPABILITIES:-all}
unset LIBGL_ALWAYS_SOFTWARE
unset GALLIUM_DRIVER
unset MESA_LOADER_DRIVER_OVERRIDE
export XDG_RUNTIME_DIR=/tmp/runtime
mkdir -p "$XDG_RUNTIME_DIR" /opt/gta-cloud-br
chmod 700 "$XDG_RUNTIME_DIR"

command -v nvidia-smi >/dev/null 2>&1 || { echo "ERRO: nvidia-smi não encontrado. O container precisa ser iniciado com --gpus all e NVIDIA Container Toolkit."; exit 1; }
nvidia-smi || { echo "ERRO: GPU NVIDIA não está acessível no container."; exit 1; }

cat >/tmp/gta-cloud-xorg.conf <<'EOF'
Section "Device"
    Identifier "NVIDIA0"
    Driver "nvidia"
    Option "AllowEmptyInitialConfiguration" "true"
    Option "UseDisplayDevice" "none"
EndSection
Section "Screen"
    Identifier "Screen0"
    Device "NVIDIA0"
    DefaultDepth 24
    SubSection "Display"
        Depth 24
        Virtual 1280 720
    EndSubSection
EndSection
Section "ServerLayout"
    Identifier "Layout0"
    Screen 0 "Screen0"
EndSection
EOF

Xorg :0 -config /tmp/gta-cloud-xorg.conf -noreset -logfile /tmp/xorg.log >/tmp/xorg-stdout.log 2>&1 &
for i in $(seq 1 30); do
  if xdpyinfo -display :0 >/dev/null 2>&1; then break; fi
  sleep 1
done
xdpyinfo -display :0 >/dev/null 2>&1 || { echo "ERRO: Xorg NVIDIA não iniciou."; cat /tmp/xorg.log /tmp/xorg-stdout.log 2>/dev/null || true; exit 1; }
RENDERER=$(DISPLAY=:0 glxinfo -B 2>/dev/null | sed -n 's/^OpenGL renderer string: //p' | head -n 1)
case "$RENDERER" in
  *NVIDIA*) echo "GPU REAL CONFIRMADA: $RENDERER" ;;
  *) echo "ERRO: renderizador NVIDIA não confirmado (renderer='$RENDERER'). Recusando fallback para CPU."; cat /tmp/xorg.log 2>/dev/null || true; exit 1 ;;
esac

openbox >/tmp/openbox.log 2>&1 &
xsetroot -solid '#101923' || true
python3 /usr/local/bin/gta-cloud-game-api.py >/tmp/game-api.log 2>&1 &
for i in $(seq 1 20); do
  if curl -fsS http://127.0.0.1:8765/api/status >/dev/null 2>&1; then break; fi
  sleep 1
done
curl -fsS http://127.0.0.1:8765/api/status >/dev/null || { cat /tmp/game-api.log; exit 1; }
echo "GTA CLOUD BR GPU PLAYER online em :8765. NVIDIA real confirmada; player de navegador pronto."
wait
