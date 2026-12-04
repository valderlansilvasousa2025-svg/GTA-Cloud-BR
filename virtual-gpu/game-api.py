#!/usr/bin/env python3
"""GTA CLOUD BR: NVIDIA hardware-accelerated browser player."""
import json
import os
import re
import shutil
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path("/opt/gta-cloud-br")
GAMES = {
    "supertuxkart": {"name": "SuperTuxKart", "command": "supertuxkart",
        "description": "Corrida arcade 3D.", "keys": {"up":"Up", "down":"Down", "left":"Left", "right":"Right", "a":"space", "b":"n"}},
    "openttd": {"name": "OpenTTD", "command": "openttd",
        "description": "Simulador de transporte.", "keys": {"up":"Up", "down":"Down", "left":"Left", "right":"Right", "a":"Return", "b":"Escape"}},
    "supertux": {"name": "SuperTux", "command": "supertux2",
        "description": "Plataforma 2D.", "keys": {"up":"Up", "down":"Down", "left":"Left", "right":"Right", "a":"space", "b":"Escape"}},
}
active_game = None
active_lock = threading.Lock()

def gpu_details():
    gpu_name = ""
    renderer = ""
    try:
        result = subprocess.run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
            capture_output=True, text=True, timeout=5, check=True)
        gpu_name = result.stdout.strip().splitlines()[0]
    except Exception:
        pass
    try:
        result = subprocess.run(["glxinfo", "-B"], capture_output=True, text=True,
            timeout=5, check=True, env={**os.environ, "DISPLAY": ":0"})
        match = re.search(r"^OpenGL renderer string:\s*(.+)$", result.stdout, re.M)
        if match:
            renderer = match.group(1).strip()
    except Exception:
        pass
    hardware = bool(gpu_name and "NVIDIA" in renderer.upper())
    return {"hardware_gpu": hardware, "gpu_name": gpu_name or None,
        "renderer": renderer or "não detectado"}

class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_json(200, {"ok": True})

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            try:
                body = (ROOT / "index.html").read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(body)
            except OSError:
                self.send_json(500, {"ok": False, "error": "Painel não encontrado"})
            return
        if self.path == "/api/status":
            games = []
            for game_id, item in GAMES.items():
                games.append({"id": game_id, "name": item["name"], "description": item["description"],
                    "installed": shutil.which(item["command"], path=os.environ.get("PATH", "") + ":/usr/games") is not None})
            with active_lock:
                current = active_game
            gpu = gpu_details()
            return self.send_json(200, {"ok": True, "server": "online",
                **gpu, "stream": "MJPEG", "input": "xdotool", "active_game": current, "games": games})
        if self.path == "/stream.mjpg":
            return self.stream_screen()
        return self.send_json(404, {"ok": False, "error": "Rota não encontrada"})

    def stream_screen(self):
        self.close_connection = True
        command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "x11grab",
            "-video_size", "1280x720", "-framerate", "12", "-i", ":0.0",
            "-vf", "scale=960:-2", "-q:v", "8", "-f", "image2pipe", "-vcodec", "mjpeg", "pipe:1"]
        try:
            proc = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=0)
        except OSError:
            return self.send_json(503, {"ok": False, "error": "O codificador de vídeo não está disponível"})
        self.send_response(200)
        self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Connection", "close")
        self.end_headers()
        buffer = b""
        try:
            while True:
                chunk = proc.stdout.read(4096)
                if not chunk:
                    break
                buffer += chunk
                while True:
                    start = buffer.find(b"\xff\xd8")
                    end = buffer.find(b"\xff\xd9", start + 2) if start >= 0 else -1
                    if start < 0 or end < 0:
                        if start < 0 and len(buffer) > 2:
                            buffer = buffer[-1:]
                        break
                    frame = buffer[start:end + 2]
                    buffer = buffer[end + 2:]
                    self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: " +
                        str(len(frame)).encode() + b"\r\n\r\n" + frame + b"\r\n")
                    self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                proc.kill()

    def do_POST(self):
        global active_game
        if self.path not in ("/api/launch", "/api/input"):
            return self.send_json(404, {"ok": False, "error": "Rota não encontrada"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 2048:
                return self.send_json(400, {"ok": False, "error": "Pedido inválido"})
            data = json.loads(self.rfile.read(length))
            game_id = data.get("id")
            item = GAMES.get(game_id)
            if not item:
                return self.send_json(400, {"ok": False, "error": "Este título ainda não está instalado nem habilitado neste servidor"})
            if self.path == "/api/launch":
                executable = shutil.which(item["command"], path=os.environ.get("PATH", "") + ":/usr/games")
                if not executable:
                    return self.send_json(503, {"ok": False, "error": "Este jogo não está instalado neste servidor"})
                env = os.environ.copy()
                env["DISPLAY"] = ":0"
                subprocess.Popen([executable], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
                with active_lock:
                    active_game = game_id
                return self.send_json(200, {"ok": True, "id": game_id, "name": item["name"], "message": item["name"] + " iniciado"})
            action = data.get("action")
            state = data.get("state")
            key = item["keys"].get(action)
            if not key or state not in ("down", "up"):
                return self.send_json(400, {"ok": False, "error": "Comando de controle inválido"})
            verb = "keydown" if state == "down" else "keyup"
            subprocess.run(["xdotool", "key", "--clearmodifiers", verb, key], check=False,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2)
            return self.send_json(200, {"ok": True})
        except Exception:
            return self.send_json(500, {"ok": False, "error": "Não foi possível processar o comando"})

    def log_message(self, *_args):
        pass

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8765), Handler).serve_forever()
