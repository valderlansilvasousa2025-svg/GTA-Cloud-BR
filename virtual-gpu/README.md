# GTA CLOUD BR — Desktop container

This container provides a browser-accessible Linux desktop for testing. It is **not** a gaming GPU and does not run GTA VI.

## Included
- Debian Linux container
- 1280×720 virtual display (Xvfb) and Openbox
- Mesa llvmpipe software rendering (CPU)
- noVNC browser access on container port 6080
- VNC password authentication (minimum 12 characters)
- Restart policy `unless-stopped`

## Start on an always-on Linux container host

1. Deploy this directory on a Linux host/provider that supports Docker Compose and persistent containers.
2. Copy `.env.example` to `.env`.
3. Set a unique password of at least 12 characters in `.env`. Do not commit the real `.env` file.
4. Start it:

```sh
docker compose up -d --build
docker compose logs -f
```

5. Open the provider's HTTPS application URL mapped to container port **6080**. The noVNC page will ask for the VNC password.

If using your own server, the URL is `http://SERVER-IP:6080/vnc.html` only for a trusted private network. For public internet access, use the hosting provider's HTTPS ingress with access controls; do not expose plain HTTP or the VNC port 5900 publicly. No manual tunnel is included or required when the provider supplies a public HTTPS port/domain.

## Environment

| Variable | Default | Meaning |
|---|---|---|
| `VNC_PASSWORD` | required | Password for desktop access; minimum 12 characters |
| `HOST_PORT` | `6080` | Host port mapped to container port 6080 |
| `LAUNCH_BROWSER` | `1` | Open Chromium inside the desktop |

## Honest limitations

- llvmpipe renders with the CPU. It does not create virtual GPU hardware or add GPU power.
- Modern 3D games, especially GTA VI, are not expected to run usefully in this CPU-only container.
- The container stays running only while its host/provider keeps it running. GitHub Actions and GitHub Pages do not provide an always-on VM.
- Browser access from outside requires a hosting provider/server with a public HTTPS ingress or a configured public IP and secure HTTPS reverse proxy. This repository cannot provision that infrastructure by itself.
- This is a remote desktop test, not yet a low-latency game-streaming service.

## Next stage

Provision a persistent Linux host with a supported gaming GPU, then integrate and test a dedicated game-streaming stack such as Quasar. Install only games you own or are authorized to use.
