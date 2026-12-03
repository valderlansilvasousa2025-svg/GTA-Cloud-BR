# GTA CLOUD BR — Virtual GPU (CPU mode)

This is a **software-rendered virtual display**, not a cloud GPU and not a GTA VI server.

## What it does
- Creates a 1280×720 virtual X display with Xvfb.
- Uses Mesa **llvmpipe** to render OpenGL on the CPU.
- Provides a browser-accessible desktop through noVNC on port 6080.
- Starts Chromium as a basic visual test.

## What it does not do
- It does not create extra GPU hardware or GPU compute capacity.
- It does not provide a game-streaming engine, game installation, or GTA VI.
- CPU rendering is much slower than a real gaming GPU and may not run modern games.
- GitHub Pages and GitHub Actions are not persistent game hosts. This container must run on an always-on Linux machine/server with Docker Compose.

## Run on a Linux host with Docker Compose

From this directory:

```sh
docker compose up -d --build
docker compose logs -f
```

Then open `http://HOST:6080/vnc.html` on the same trusted network.

**Security:** noVNC is exposed without a password in this starter setup. Do not publish port 6080 to the public internet. For remote access, put it behind authenticated HTTPS/VPN first and configure access controls.

## Check the renderer

The container logs print the OpenGL renderer. In CPU mode it should report llvmpipe. If it reports a hardware renderer, the environment is not operating in CPU-only mode.

## Next real step

To turn this into actual cloud gaming, a persistent host is still required. For acceptable modern-game performance, that host needs a supported GPU or a paid/authorized GPU-backed service. This CPU-only module is a working display/compatibility test, not a substitute for that host.
