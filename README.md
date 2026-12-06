# MEUS MAPAS FOCO — V1.5

Organização pessoal para concurseiros: foco, agenda, rotina e progresso. A leitura, anotações e apostilas ficam no Goodnotes. Sem servidor, biblioteca ou leitor PDF.

## Executar

Abra `index.html` em um servidor estático (por exemplo `python -m http.server 8000`) ou use o HTML independente fornecido na entrega. Para publicar no GitHub Pages, configure Settings → Pages → Build and deployment → Source → GitHub Actions. Execute o workflow Pages ou envie um commit para main. URL prevista: https://saling-vitor.github.io/FocoTDAH/.

## Dados

Armazenamento local do navegador, sem envio de registros de energia, estudo ou concentração ao GitHub. Importe o backup JSON exportado da V1.4 (o site tem uma origem diferente do HTML local). Exportação JSON/CSV permanece disponível. Fontes, logotipo e textura usam os recursos públicos do painel original com alternativas quando a rede não está disponível. O portal original não é modificado.

## Estrutura

- `assets/js/app.js` — lógica herdada da V1.4.
- `assets/js/interface.js` — navegação, personalização e revelação progressiva V1.5.
- `assets/css/app.css` — estilos herdados.
- `assets/css/interface.css` — acessibilidade, simplicidade e preferências V1.5.
- `tests/smoke.py` — testes Chromium/Playwright.

## Testes

Instale Python Playwright e Chromium. Execute `python tests/smoke.py` (usa `/usr/bin/chromium` no Linux). Os testes carregam o HTML diretamente, com armazenamento simulado e rede bloqueada. Não substituem a homologação de armazenamento nativo e publicação real.

## Design

Referência: https://github.com/saling-vitor/painelestudos. Nanquim, Latão, Vidro Nanquim, Archivo e IBM Plex Mono. Cartões sólidos e vidro apenas na navegação. A V1.5 usa uma camada separada para evitar regressões no motor.
