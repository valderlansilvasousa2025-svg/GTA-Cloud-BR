# GTA CLOUD BR

Projeto experimental para construir uma experiência de desktop remoto e, futuramente, cloud gaming acessível pelo Android e navegador.

## O que existe agora

- [x] Portal web responsivo em `index.html`.
- [x] Demo de direção 2D em `demo.html` (protótipo próprio, não é GTA).
- [x] Container Linux com Xvfb, Openbox, Chromium e noVNC.
- [x] Renderização Mesa llvmpipe pela CPU para desktop básico.
- [x] Workflow manual que tenta publicar o desktop por HTTPS durante até 5 horas.
- [ ] Hospedagem persistente.
- [ ] GPU física compatível para jogos.
- [ ] Motor de streaming de baixa latência, áudio e controles.
- [ ] Testes reais de desempenho e compatibilidade.

## Iniciar o desktop temporário pelo GitHub Actions

1. Abra [Secrets do repositório](https://github.com/valderlansilvasousa2025-svg/GTA-Cloud-BR/settings/secrets/actions/new).
2. Crie o secret `VNC_PASSWORD` com qualquer tamanho (não deixe vazio). Atenção: o VNC clássico usa somente os primeiros 8 caracteres; os demais são ignorados. Não envie essa senha no chat nem a publique.
3. Abra [GitHub Actions](https://github.com/valderlansilvasousa2025-svg/GTA-Cloud-BR/actions).
4. Selecione **GTA CLOUD BR - Desktop remoto por 5 horas** e toque em **Run workflow**.
5. Nos logs da etapa **Abrir túnel HTTPS temporário**, procure `LINK GTA CLOUD BR`. Abra o endereço terminado em `/vnc.html` e entre com sua senha.

O endereço `trycloudflare.com` é temporário e muda a cada execução. O workflow tenta manter o runner ativo por até 5 horas, mas o GitHub pode encerrar a execução antes por limites ou falhas. A sessão não é permanente.


## Jogos gratuitos instalados automaticamente

A imagem do desktop instala, durante o build, três jogos livres pelos pacotes oficiais do Debian:

- **SuperTuxKart** — corrida arcade 3D.
- **OpenTTD** — simulação de transporte, com gráficos OpenGFX livres.
- **SuperTux** — plataforma 2D.

Quando a sessão remota estiver aberta, a seção **Jogos gratuitos na nuvem** do painel consulta a API local e os botões iniciam os executáveis instalados no desktop. A lista é fechada e só permite iniciar esses três programas.

A instalação ocorre na construção da imagem. Em uma execução do GitHub Actions, os arquivos ficam no runner temporário e são descartados quando a sessão termina. Isso não cria armazenamento permanente nem uma GPU. O SuperTuxKart pode ter desempenho baixo porque a imagem atual usa renderização por CPU (llvmpipe). O painel GTA continua sendo catálogo; estes três jogos livres são uma biblioteca separada e não são jogos GTA.

## Desktop local com Docker

Consulte [virtual-gpu/README.md](virtual-gpu/README.md). Em um host Linux com Docker Compose, copie `virtual-gpu/.env.example` para `.env`, configure uma senha de qualquer tamanho (o VNC usa somente os primeiros 8 caracteres) e execute `docker compose up -d --build`. O acesso local fica em `http://127.0.0.1:6080/vnc.html`.

## Publicar somente o portal

GitHub Pages pode hospedar o portal estático, mas não executa containers, jogos ou máquinas virtuais. Para publicar, abra **Settings → Pages**, escolha **Deploy from a branch**, branch `main` e pasta `/(root)`. Não use o workflow antigo de Jekyll: ele foi removido porque não é necessário para estes arquivos estáticos.

## Limitações importantes

O desktop atual usa Mesa llvmpipe, que desenha gráficos pela CPU. Isso não cria uma GPU virtual de jogos e não oferece desempenho para GTA VI. GitHub Actions é um runner temporário, não um servidor permanente. Um serviço real de cloud gaming exige um host Linux com GPU compatível, drivers, rede, streaming de baixa latência, controles, segurança e jogos devidamente licenciados.

Não há promessa de executar GTA VI gratuitamente: isso depende de disponibilidade oficial para PC, hardware adequado, licença e custos de infraestrutura.

## Segurança

- Nunca faça commit de `.env`, senhas, tokens ou chaves privadas.
- A senha VNC clássica considera somente os primeiros 8 caracteres.
- Qualquer pessoa que obtenha o link temporário pode chegar à tela de autenticação; mantenha a senha privada.
- Não exponha a porta VNC 5900 diretamente à internet.
- Instale apenas jogos que você possui ou tem autorização para usar.
