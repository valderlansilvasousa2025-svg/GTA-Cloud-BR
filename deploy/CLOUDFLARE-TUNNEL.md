# Acesso público temporário por até 5 horas

O workflow cria um Cloudflare Quick Tunnel temporário automaticamente. Não precisa criar conta Cloudflare, hostname nem token para esse modo.

## Configuração única

No GitHub, abra **Settings → Secrets and variables → Actions → New repository secret** e crie:
- Nome: `VNC_PASSWORD`
- Valor: qualquer senha não vazia, com o tamanho que você preferir. Atenção: o VNC clássico usa somente os primeiros 8 caracteres; o restante não participa da autenticação.

Nunca coloque a senha em arquivos, commits, mensagens ou prints públicos.

## Iniciar

1. Abra **Actions → GTA CLOUD BR - Desktop remoto por 5 horas**.
2. Toque em **Run workflow**.
3. Aguarde a etapa **Abrir túnel HTTPS temporário**.
4. Abra os logs dessa etapa e procure **LINK GTA CLOUD BR**. O endereço também fica nos logs da execução.
5. Entre com a senha VNC cadastrada.

## Limites e segurança

- O link `trycloudflare.com` é temporário e muda a cada execução.
- O runner do GitHub encerra a sessão em até 5 horas; não é hospedagem permanente.
- Qualquer pessoa que obtenha o endereço pode alcançar a tela de login VNC; mantenha a senha privada.
- O desktop usa renderização gráfica por CPU (Mesa llvmpipe), não uma GPU física/virtual de jogos. Não garante executar GTA V ou GTA VI.
