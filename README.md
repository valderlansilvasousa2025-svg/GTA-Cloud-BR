# GTA CLOUD BR

Projeto experimental para investigar uma plataforma de cloud gaming acessível por Android e navegadores.

## Estado atual

- [x] Página inicial responsiva em `index.html`
- [x] Identidade visual GTA CLOUD BR
- [x] Painel informativo de status
- [x] Documentação inicial
- [ ] Servidor de jogos com GPU
- [ ] Captura e codificação de vídeo
- [ ] Transporte de streaming de baixa latência
- [ ] Controles remotos e sessão de usuário
- [ ] Testes reais de latência, estabilidade e compatibilidade

**Importante:** a versão atual é somente uma interface web informativa. Ela não inicia jogos, não fornece uma sessão de cloud gaming e não transmite GTA VI. O status exibido é estático e informa que os serviços ainda não foram configurados.

## Abrir localmente

Abra `index.html` em um navegador moderno. Não há dependências, etapa de build ou instalação necessária para visualizar a interface.

## Publicar como GitHub Pages

1. No repositório, abra **Settings → Pages**.
2. Em **Build and deployment**, selecione **Deploy from a branch**.
3. Escolha a branch `main` e a pasta `/(root)`.
4. Salve e aguarde a publicação. O endereço do site aparecerá na própria página de configurações do Pages.

A publicação do GitHub Pages é separada dos commits deste projeto e pode exigir habilitação nas configurações do repositório.

## Arquitetura futura (ainda não implementada)

Uma solução real exigirá, no mínimo:

1. Um host de jogos com GPU e drivers compatíveis.
2. Um serviço de sessão isolado e gerenciamento seguro de usuários.
3. Captura de tela e codificação de vídeo por hardware.
4. Transporte de baixa latência (por exemplo, WebRTC) e sinalização.
5. Entrada do controle/teclado/toque encaminhada ao host com validação.
6. Monitoramento, limites de uso, proteção de rede e gestão de custos.

A escolha da arquitetura depende do hardware, orçamento, região dos usuários e licenças dos jogos. Não há promessa de executar GTA VI gratuitamente: isso depende de infraestrutura compatível e de custos que precisam ser avaliados.

## Desenvolvimento

- Interface: HTML, CSS e JavaScript nativos (sem dependências externas).
- Alvo: navegadores modernos em Android, iOS e desktop.
- Branch principal: `main`.

## Repositório

https://github.com/valderlansilvasousa2025-svg/GTA-Cloud-BR
