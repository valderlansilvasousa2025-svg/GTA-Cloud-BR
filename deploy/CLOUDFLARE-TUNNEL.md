# Publicar o desktop por até 5 horas

Este repositório pode iniciar o desktop Linux e um túnel Cloudflare dentro de um runner do GitHub Actions. A sessão dura no máximo 5 horas; o GitHub pode interrompê-la antes. Isso não é hospedagem permanente.

## Preparação única (precisa ser feita na conta do responsável)

1. Criar um Cloudflare Tunnel no painel Cloudflare Zero Trust.
2. Em **Public Hostname**, apontar um subdomínio controlado pelo responsável para o serviço `http://gta-cloud-br-desktop:6080` quando usar o workflow (o túnel e o desktop compartilham a rede Docker `gta-cloud-br-net`).
3. Copiar o token do túnel.
4. No GitHub, abrir **Settings → Secrets and variables → Actions → New repository secret** e criar:
   - `CLOUDFLARED_TUNNEL_TOKEN`: token do túnel.
   - `VNC_PASSWORD`: senha forte com pelo menos 8 caracteres.
5. Nunca colocar esses valores em arquivos, commits, mensagens ou prints públicos.

## Iniciar

1. Abrir **Actions → GTA CLOUD BR - Desktop remoto por 5 horas**.
2. Tocar em **Run workflow**.
3. Aguardar os passos de inicialização.
4. Abrir o hostname HTTPS que foi configurado no painel Cloudflare e informar a senha VNC quando solicitada.

## Limites reais

- O runner do GitHub é temporário. A sessão encerra em até 5 horas e o endereço deixa de responder quando o runner termina.
- O túnel não cria uma GPU. O desktop usa Mesa llvmpipe por CPU.
- Este ambiente é um desktop Linux remoto; ainda não é uma máquina de jogos com GPU dedicada, nem garante executar GTA V/VI.
- O workflow requer os dois Secrets acima e um hostname configurado no Cloudflare. Não inventa nem gera automaticamente um domínio.
- Para ficar ligado 24/7 é necessário migrar o container para uma hospedagem persistente.
