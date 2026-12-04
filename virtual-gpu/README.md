# GTA CLOUD BR — Mobile browser game player

This container serves a browser game player with a live MJPEG screen and touch controls. It does **not** use VNC or noVNC.

## Included
- Debian Linux container with Xvfb and Openbox
- Mesa llvmpipe software rendering (CPU only)
- MJPEG screen stream served directly to the browser
- Touch D-pad and A/B buttons for the installed game profiles
- Allow-listed launch and keyboard input API
- SuperTuxKart, OpenTTD and SuperTux

## Start on a Linux Docker host

1. Copy `.env.example` to `.env` if you want to change the public host port.
2. Start the container:

```sh
docker compose up -d --build
docker compose logs -f
```

3. Open `http://SERVER-IP:8765/` on the phone or browser. For public use, place the service behind HTTPS ingress and access controls.

## Mobile controls

The player opens over the whole screen. Use the D-pad and A/B buttons; press and hold for continuous movement. The control profile changes with the selected installed game. Current profiles:
- SuperTuxKart: arrows, accelerate/action and secondary action.
- OpenTTD: arrow keys, confirm and cancel. The game still relies on mouse-like menus, so touch coverage is limited.
- SuperTux: arrows, jump/action and cancel.

The stream uses MJPEG at 12 FPS and 960px wide to keep the implementation simple and avoid VNC/noVNC. This is bandwidth-heavy and may have noticeable latency. It is a first working transport prototype, not equivalent to WebRTC or a commercial cloud-gaming service.

## Honest limitations

- llvmpipe renders with the CPU. It does not create virtual GPU hardware.
- Only the three installed games above are launchable by this container. The 100-item catalogue is not 100 installed games.
- Commercial games require a valid license and compatible hardware.
- GitHub Actions is temporary and is not an always-on host. A workflow run can stop before five hours due to platform limits.
- Audio streaming is not implemented yet.
