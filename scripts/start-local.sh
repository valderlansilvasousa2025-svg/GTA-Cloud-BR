#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")/../virtual-gpu"
if [ ! -f .env ]; then
  cp .env.example .env
  echo "Criei virtual-gpu/.env. Edite VNC_PASSWORD antes de continuar."
  exit 1
fi
docker compose up -d --build
echo "Desktop local: http://127.0.0.1:6080/vnc.html"
