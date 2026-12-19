# Porteiro das músicas (Cloudflare)

- Bucket R2 privado: `intentio-musicas`. Cada pasta é uma playlist; `capa.jpg|png|webp` na pasta vira a capa.
- Worker: `intentio-musica` → https://intentio-musica.vitorsaling.workers.dev (código em `intentio-musica.js`).
- Associação: `MUS` → bucket `intentio-musicas`.
- Variáveis: `SUPA` (endereço do Supabase), `PUB` (chave pública do Supabase), `ALLOW` (e-mails ou ids liberados, separados por vírgula), `SEGREDO` (segredo dos links, tipo Segredo), `ORIGENS` (opcional; padrão https://saling-vitor.github.io).
- Rotas: `GET /lista` (com o login da nuvem do Intentio) e `GET /a/<arquivo>?e=&s=` (link assinado, vale 6 h, aceita Range).
- Para atualizar o código: painel da Cloudflare → Workers → intentio-musica → Editar código → colar → Implantar.
