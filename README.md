# GTA CLOUD BR

Projeto experimental para investigar uma plataforma de cloud gaming acessível por Android e navegadores.

## Estado atual

- [x] Página inicial responsiva em `index.html`
- [x] Identidade visual GTA CLOUD BR e painel informativo
- [x] Container Linux de desktop remoto em `virtual-gpu/`
- [x] Acesso no navegador via noVNC com autenticação por senha
- [x] Configuração Docker Compose com política de reinício
- [ ] Hospedagem persistente/publicação de URL HTTPS
- [ ] Host de jogos com GPU compatível
- [ ] Captura/codificação de vídeo e streaming de baixa latência
- [ ] Sessões de usuário e controles remotos para jogos
- [ ] Testes reais de latência, estabilidade e compatibilidade

**Importante:** o container atual é um desktop Linux de teste com renderização Mesa llvmpipe pela CPU. Ele não cria GPU, não equivale a uma VM de jogos com aceleração gráfica e não executa GTA VI com desempenho de cloud gaming. O container ainda não está hospedado nem acessível por uma URL pública.

## Iniciar uma sessão remota por até 5 horas

O workflow **GTA CLOUD BR - Desktop remoto por 5 horas** inicia o desktop e o túnel Cloudflare. Antes de executar, configure os Secrets `VNC_PASSWORD` e `CLOUDFLARED_TUNNEL_TOKEN` e o Public Hostname conforme [deploy/CLOUDFLARE-TUNNEL.md](deploy/CLOUDFLARE-TUNNEL.md). A sessão não é permanente: termina em até 5 horas ou quando o runner for encerrado.

## Container de desktop

Consulte [virtual-gpu/README.md](virtual-gpu/README.md). Ele descreve como iniciar o container em um host Linux com Docker Compose e acessar a área de trabalho pelo navegador. O host precisa ser uma máquina/serviço que permaneça ligado e ofereça uma porta HTTPS pública; o repositório sozinho não fornece hospedagem.

## Abrir o portal

Abra `index.html` em um navegador moderno. Não há dependências, etapa de build ou instalação necessária para visualizar a interface.

## Publicar o portal como GitHub Pages

1. No repositório, abra **Settings → Pages**.
2. Em **Build and deployment**, selecione **Deploy from a branch**.
3. Escolha a branch `main` e a pasta `/(root)`.
4. Salve e aguarde a publicação. O endereço do site aparecerá nas configurações do Pages.

GitHub Pages hospeda arquivos estáticos; não executa containers, jogos ou máquinas virtuais. GitHub Actions também não é um servidor persistente.

## Streaming real de jogos

A arquitetura de streaming considerada está documentada em [CLOUD-SERVER.md](CLOUD-SERVER.md). Um serviço real exige host Linux com GPU suportada, drivers, rede adequada, serviço de streaming e testes de ponta a ponta. Não há promessa de executar GTA VI gratuitamente: isso depende de hardware, disponibilidade oficial para PC, licença do jogo e custos de infraestrutura.

## Segurança

- Não coloque senhas, tokens ou chaves privadas no repositório.
- Use senha forte para o desktop e HTTPS com controles de acesso no host público.
- Não exponha a porta VNC 5900 diretamente à internet.
- Instale apenas jogos que você possui ou tem autorização para usar.

## Repositório

https://github.com/valderlansilvasousa2025-svg/GTA-Cloud-BR
