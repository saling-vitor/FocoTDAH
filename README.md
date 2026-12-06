# MEUS MAPAS FOCO — V2.0

Organização pessoal para concurseiros com TDAH. Goodnotes é o ambiente de leitura e aprendizagem. Sem biblioteca, leitor PDF ou servidor de dados.

## Instalação e uso

https://saling-vitor.github.io/FocoTDAH/ — abra com rede uma vez. Em Chrome/Edge (Windows) ou Chrome (Android), use o menu de instalação. No Safari do iPhone/iPad, Compartilhar → Adicionar à Tela de Início. As opções dependem do navegador. Configurações → Aplicativo e proteção dos dados mostra o estado do cache e permite solicitar persistência. A PWA funciona offline após concluir o cache inicial. O cronômetro usa marcas de tempo, não promete notificações com o sistema suspenso.

## Dados e atualização

A chave de armazenamento da V1.5 é preservada. A PWA mantém snapshots de início e última alteração de sete datas com registros em IndexedDB; exporte JSON para fora do navegador. Não há sincronização ou criptografia própria. Limpar dados do site, trocar de perfil/dispositivo ou usar modo privado pode causar perda de registros; a persistência depende do navegador. A exclusão total apaga também as cópias automáticas. Restauração não reinicia sessões antigas. Não feche o app durante uma sessão se não desejar que a contagem continue conforme o relógio. Novos caches são instalados integralmente e aguardam o fechamento das janelas antigas; nunca forçam recarga durante o estudo. A versão do cache deve mudar a cada alteração de recursos.

## Arquitetura e testes



- `assets/js/app.js` — lógica herdada da V1.4.
- `assets/js/interface.js` — navegação, personalização e revelação progressiva V1.5.
- `assets/css/app.css` — estilos herdados.
- `assets/css/interface.css` — acessibilidade, simplicidade e preferências V1.5.
- `tests/smoke.py` — testes Chromium/Playwright.


- `assets/js/pwa.js` — instalação, persistência, backups e atualização.
- `sw.js` / `manifest.webmanifest` — cache offline e metadados.
- `tests/pwa.py` — teste de armazenamento real, Service Worker, offline e cronômetro em subdiretório.

Execute `pip install playwright==1.56.0`, `python -m playwright install chromium`, `python tests/smoke.py` e `python tests/pwa.py`. Opcionalmente defina CHROMIUM_PATH. Workflow Pages executa testes antes de publicar.

## Design e procedência

Nanquim, Latão e Vidro Nanquim. Logo, topografia, ícones de instalação e fontes copiadas sem alteração de saling-vitor/painelestudos. Licenças das fontes em assets/fonts. Nenhum arquivo do painel original foi alterado.

O workflow também compara os hashes SHA-256 dos arquivos publicados e executa um teste em Chromium no endereço HTTPS real após cada deploy. Os dados de teste usam um perfil descartável.
