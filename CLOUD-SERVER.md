# Servidor real do GTA CLOUD BR

## Arquitetura escolhida

O projeto vai usar **Quasar** como motor de streaming auto-hospedado, mantendo a marca e o portal GTA CLOUD BR próprios.

- Portal deste projeto: interface e entrada para o serviço.
- Motor de sessões e streaming: Quasar (código aberto, MIT).
- Transporte: WebRTC diretamente entre navegador e host.
- Controles: toque, teclado, mouse e gamepad compatível.
- Host: Linux com GPU compatível, driver gráfico, Docker/Podman e conexão de rede adequada.

Documentação do motor: https://accreleus.github.io/quasar/

Código-fonte: https://github.com/accreleus/quasar

## Requisito que não pode ser substituído por GitHub Pages

GitHub Pages hospeda somente arquivos estáticos. Ele não executa jogos, não oferece GPU e não transmite vídeo. GitHub Actions também não é um servidor de jogos persistente.

Para uma sessão real, é obrigatório ter uma máquina Linux com GPU compatível e acesso de rede direto entre o navegador e o host. Um celular Android sozinho não substitui esse servidor para executar jogos de PC.

## Preparar o host

1. Disponibilize uma máquina Linux dedicada com GPU suportada e espaço para os jogos.
2. Instale o driver da GPU e Docker Engine (ou Podman, conforme a documentação oficial).
3. Abra o assistente oficial de instalação do Quasar: https://accreleus.github.io/quasar/start/quickstart/
4. Selecione o sistema operacional, motor de containers, fabricante da GPU, armazenamento e endereço HTTPS do host.
5. Execute os comandos que o assistente gerar **na máquina Linux com GPU**. Não execute comandos de instalação de servidor no celular como se ele fosse o host.
6. Abra o endereço HTTPS gerado pelo Quasar, conclua a configuração inicial, cadastre a biblioteca de jogos e teste uma sessão local.
7. Só depois configure acesso remoto seguro. O vídeo WebRTC precisa alcançar o host diretamente; publicar apenas o portal no GitHub Pages não basta.

## Segurança e publicação

- Não coloque senhas, tokens, chaves privadas ou códigos de pareamento neste repositório.
- Não exponha portas administrativas diretamente à internet.
- Use HTTPS, contas individuais e convites restritos.
- Instale apenas jogos que você possui ou tem autorização para usar.
- Teste primeiro na rede local e verifique latência, áudio, vídeo e controles antes de anunciar o serviço.

## Estado honesto

| Parte | Estado |
|---|---|
| Portal GTA CLOUD BR | Código no repositório |
| Motor de streaming escolhido | Quasar |
| Host Linux com GPU | Ainda não provisionado |
| Quasar instalado e configurado | Pendente |
| Streaming real pelo navegador | Pendente de host |
| GTA VI | Não configurado; depende de disponibilidade oficial para PC, hardware e licença |

**Não declare o serviço como online até uma sessão real ser iniciada e testada pelo navegador.**
