#!/usr/bin/env python3
"""Local allow-listed launcher API for free Debian-packaged games."""
import json
import os
import shutil
import subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

GAMES = {
    "supertuxkart": {"name": "SuperTuxKart", "command": "supertuxkart", "description": "Corrida arcade 3D gratuita e de código aberto."},
    "openttd": {"name": "OpenTTD", "command": "openttd", "description": "Simulador de transporte e construção de cidades."},
    "supertux": {"name": "SuperTux", "command": "supertux2", "description": "Plataforma 2D gratuito inspirado nos jogos clássicos."},
}

class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send(204, {})

    def do_GET(self):
        if self.path not in ("/api/status", "/api/games"):
            return self._send(404, {"ok": False, "error": "Rota não encontrada"})
        games = []
        for game_id, item in GAMES.items():
            games.append({
                "id": game_id,
                "name": item["name"],
                "description": item["description"],
                "installed": shutil.which(item["command"], path=os.environ.get("PATH", "") + ":/usr/games") is not None,
            })
        self._send(200, {
            "ok": True,
            "server": "online",
            "renderer": "CPU / Mesa llvmpipe",
            "hardware_gpu": False,
            "games": games,
        })

    def do_POST(self):
        if self.path != "/api/launch":
            return self._send(404, {"ok": False, "error": "Rota não encontrada"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 2048:
                return self._send(400, {"ok": False, "error": "Pedido inválido"})
            data = json.loads(self.rfile.read(length))
            game_id = data.get("id")
            item = GAMES.get(game_id)
            if not item:
                return self._send(400, {"ok": False, "error": "Jogo não permitido"})
            executable = shutil.which(item["command"], path=os.environ.get("PATH", "") + ":/usr/games")
            if not executable:
                return self._send(503, {"ok": False, "error": "Este jogo não está instalado neste servidor"})
            env = os.environ.copy()
            env["DISPLAY"] = ":0"
            subprocess.Popen([executable], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
            self._send(200, {"ok": True, "message": item["name"] + " iniciado no desktop remoto"})
        except Exception:
            self._send(500, {"ok": False, "error": "Não foi possível iniciar o jogo"})

    def log_message(self, *_args):
        pass

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
