# GTA CLOUD BR

Projeto experimental de cloud gaming para navegador e celular Android.

## O que existe nesta versão

- [x] Catálogo com exatamente 100 fichas.
- [x] Player web em tela cheia.
- [x] Transmissão de vídeo MJPEG no navegador, sem VNC/noVNC.
- [x] Controles de toque na tela (direcional e botões A/B).
- [x] Perfis de comandos separados para os jogos livres instalados.
- [x] SuperTuxKart, OpenTTD e SuperTux instalados no container.
- [ ] GPU física de jogos.
- [ ] Áudio remoto.
- [ ] Streaming de baixa latência por WebRTC.
- [ ] Mais jogos instalados e perfis de controle testados.

## Iniciar a sessão temporária pelo GitHub Actions

1. Abra [GitHub Actions](https://github.com/valderlansilvasousa2025-svg/GTA-Cloud-BR/actions).
2. Selecione **GTA CLOUD BR - Cloud player mobile por 5 horas**.
3. Toque em **Run workflow**.
4. Nos logs, procure **LINK GTA CLOUD BR** e abra o endereço no celular.

Não precisa criar secret de senha VNC. O player é servido diretamente na raiz do link. A sessão depende do runner temporário do GitHub Actions e pode terminar antes do limite de cinco horas.

## Como funcionam os controles

O player mostra o vídeo do jogo e os botões touch por cima. Segure as setas para movimento contínuo; use A/B para as ações mapeadas no perfil de cada jogo.

Nesta primeira versão, os três jogos realmente instalados são:
- **SuperTuxKart** — corrida arcade 3D.
- **OpenTTD** — simulação de transporte; menus ainda dependem de interação tipo mouse.
- **SuperTux** — plataforma 2D.

Os outros itens do catálogo de 100 são fichas de catálogo e não ficam automaticamente instalados nem jogáveis. Não anuncie um título como pronto se o servidor não tiver o jogo e o perfil de entrada correspondente.

## Limitações importantes

O container usa Mesa llvmpipe, que renderiza pela CPU; isso não cria GPU virtual e não é adequado para GTA V/VI. MJPEG é um transporte simples, com consumo de dados alto e latência maior que WebRTC. Áudio remoto ainda não está implementado. GitHub Actions não é hospedagem permanente.

Jogos comerciais precisam de licença legítima e de hardware compatível. Não há desbloqueio de jogos pagos.

## Desenvolvimento local

Consulte [virtual-gpu/README.md](virtual-gpu/README.md) para iniciar o container em um host Linux com Docker Compose.
