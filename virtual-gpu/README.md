# GTA CLOUD BR — player móvel com GPU NVIDIA real

O player transmite a tela pelo navegador e usa controles de toque. Não utiliza VNC/noVNC.

## Requisito obrigatório de hardware

Este modo exige uma máquina Linux com:
- GPU NVIDIA física e driver NVIDIA instalado no host;
- Docker Engine;
- NVIDIA Container Toolkit configurado para Docker;
- runner GitHub Actions próprio com os rótulos `self-hosted`, `linux` e `gpu`, se for iniciado pelo workflow.

O GitHub Actions comum (`ubuntu-latest`) não recebe GPU física dedicada. O workflow de GPU fica aguardando um runner próprio até existir uma máquina GPU conectada. O projeto não cria hardware gráfico virtual e não troca silenciosamente para renderização por CPU.

## Verificação

Na inicialização, o container executa `nvidia-smi`, inicia um Xorg headless com driver NVIDIA e verifica o renderizador OpenGL com `glxinfo`. Se a GPU NVIDIA não for detectada pelo renderizador, o serviço encerra com erro. A API `/api/status` informa `hardware_gpu`, `gpu_name` e `renderer`.

## Iniciar com Docker Compose

Em um host que já tenha NVIDIA Container Toolkit:

```sh
docker compose up -d --build
docker compose logs -f
```

Abra `http://IP-DO-SERVIDOR:8765/`. Para acesso público, use HTTPS e controles de acesso.

## Jogos habilitados

- SuperTuxKart
- OpenTTD
- SuperTux

Os outros cards do catálogo não são jogos instalados. Jogos comerciais exigem licença válida e hardware compatível.

## Limitações atuais

- A GPU é usada para renderização OpenGL; o fluxo MJPEG ainda é codificado pelo FFmpeg e pode consumir CPU.
- O fluxo está em 12 FPS e 960 px; ainda não é WebRTC e não transmite áudio.
- O workflow dura no máximo 5 horas e só executa em runner Linux com GPU NVIDIA real configurado pelo proprietário.
