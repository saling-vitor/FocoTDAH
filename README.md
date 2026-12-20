# Intentio — V6.6

Do latim *intentio animi*, a mente apontada para uma coisa só. Até a V6.1 o app se chamava Animum intendere; os nomes internos de arquivos e chaves continuam os mesmos.

Organização pessoal para concurseiros com TDAH. Goodnotes é o ambiente de leitura e aprendizagem. Sem biblioteca, leitor PDF ou servidor de dados.

## Instalação e uso

https://saling-vitor.github.io/FocoTDAH/ — abra com rede uma vez. Em Chrome/Edge (Windows) ou Chrome (Android), use o menu de instalação. No Safari do iPhone/iPad, Compartilhar → Adicionar à Tela de Início. As opções dependem do navegador. Configurações → Aplicativo e proteção dos dados mostra o estado do cache e permite solicitar persistência. A PWA funciona offline após concluir o cache inicial; as artes ficam disponíveis offline depois de vistas ou baixadas em segundo plano. Novidades em CHANGELOG.md; fundamentos para TDAH em docs/V5_FOCO_TDAH.md. O cronômetro usa marcas de tempo, não promete notificações com o sistema suspenso.

## Música própria

As playlists ficam num bucket privado da Cloudflare (R2) e tocam por streaming dentro do app. Um Worker (código em `cloudflare/`) confere o login da nuvem do Intentio e devolve links assinados que expiram em 6 h. Cada pasta do bucket é uma playlist. Nada é guardado no aparelho. O mini-player e a biblioteca adotam a cor da capa ativa e glassmorphism responsivo para smartphone e iPad. Teste `node tests/musica.js`.

## Dados e atualização

A chave de armazenamento da V1.5 é preservada. A PWA mantém snapshots de início e última alteração de sete datas com registros em IndexedDB; exporte JSON para fora do navegador. Não há sincronização automática nem criptografia dos registros armazenados; V2.5 oferece transferência opcional por arquivo protegido. Limpar dados do site, trocar de perfil/dispositivo ou usar modo privado pode causar perda de registros; a persistência depende do navegador. A exclusão total apaga também as cópias automáticas. Restauração não reinicia sessões antigas. Não feche o app durante uma sessão se não desejar que a contagem continue conforme o relógio. Novos caches são instalados integralmente e aguardam o fechamento das janelas antigas; nunca forçam recarga durante o estudo. A versão do cache deve mudar a cada alteração de recursos.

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

## Experiência diária V2.1

Só 5 minutos com um toque, retomada direta, micro-passos locais por modelo (sem IA), próxima matéria do ciclo opcional, extensão voluntária para hiperfoco, pausa automática opcional, ruído marrom gerado no dispositivo, recompensas acumuladas sem streak punitivo e conforto visual. Ajustes → Meu ritmo diário. Automações desligadas por padrão. O navegador não consegue bloquear outros aplicativos ou notificações do sistema; use o Não Perturbe nativo. Áudio pode ser suspenso pelo sistema em segundo plano. Sem promessas terapêuticas. Testes `python tests/daily.py`. Cache V2.1, mesma chave de dados. Goodnotes continua exclusivo para estudo.

## Ambiente V2.2

Sons locais sintéticos marrom, rosa, branco e chuva suave; volume relativo 0–30%, sem reprodução automática. Barra e círculo regressivos sem números, ou ocultação total. Conforto sensorial, confirmação opcional de saída durante estudo, tela cheia e tela ativa (quando o navegador autorizar). Goodnotes permanece livre para uso. Nenhum bloqueio externo, monitoramento ou promessa de funcionamento de áudio/tela ativa em segundo plano. Ícones Lucide 0.456.0 oficiais, licença em assets/icons/LICENSE-lucide.txt. Preferências no mesmo banco local, cache 2.2.0. Teste adicional: python tests/environment.py.

## Motivação V2.3

Opcional e desligada por padrão: Configurações → Motivação opcional. 1 XP por minuto líquido acumulado no histórico (inclui registros anteriores e manuais, soma frações), 100 XP por nível, conquistas por marcos pessoais e evolução visual estática. Sem sequência, punição, ranking, animações, sons, bônus por duração excessiva ou notificações externas. Confirmação discreta ao salvar estudo, resumo Hoje e evolução visual podem ser desligados independentemente. Progresso derivado de registros válidos, não há saldo duplicado na importação; apagar sessões ou restaurar histórico diferente recalcula indicadores. Pausas e sessões descartadas não pontuam. Preferências preservadas no backup local, cache 2.3.0. Teste `python tests/rewards.py`.

## Atualização V2.3.1

Botão Atualizar app no rodapé lateral e barra móvel, com indicação de versão e verificação do Service Worker. Aplicação explícita após confirmar, sem sessão aberta, com cópia IndexedDB e uma única janela do FOCO. Outras janelas ou sessões abertas impedem a ativação. O cache anterior permanece até a ativação. Em atualizações de versões mais antigas, feche todas as janelas e reabra para carregar o novo botão. Não apaga registros. Teste `python tests/update.py`. Artefatos do GitHub Pages têm nome único por tentativa para permitir reexecuções.

## Inteligência adaptativa V2.4

Sugestões locais, explicáveis e desativáveis na tela Hoje, Semana e Ciclo. Sem IA externa ou leitura de apostilas. Energia não informada: 5 min; energia baixa/moderada/alta: base 5/15/25 min, teto 10/25/50 min. Mediana de sessões cronometradas recentes (28 dias, mesma energia, 3 sessões em pelo menos 2 dias; exclui manuais e durações fora de 1–120 min). Comparação descritiva de horários somente com pelo menos 2 grupos com 3 avaliações em 2 dias e diferença mínima de 0,25. Sugere revisão existente primeiro, depois ciclo incompleto opcional, atividade existente ou prioridade de edital ponderada pelo tempo recente. Retoma blocos parciais sem reordenar o ciclo. Respeita descanso, dia de prova, sessão aberta, orçamento e meta restante. O plano de até 3 blocos só é inserido após confirmação, sem duplicar pendências ou ciclos, reserva pausas e compromissos e não cria débitos. Micro-passos editáveis por leitura, revisão ou prática, sempre no Goodnotes. Preferências opcionais no backup, sem alterar a chave. Cache 2.4.0. Testes `python tests/adaptive.py`.

## Calendário e transferência V2.5

Agenda → Calendário externo: exporte atividades pendentes e provas em ICS, com intervalo e títulos genéricos opcionais. Importe VEVENTs únicos de iCalendar 2.0 com prévia, seleção e deduplicação por UID; horários fixos exportados em UTC, importação de UTC, local e fusos IANA reconhecidos. Eventos sem horário ocupam um dia e recebem duração configurável; X-FOCO-MINUTES preserva duração exportada. Recorrências, múltiplos dias inteiros, horários ambíguos e eventos sem duração ou fora dos limites são informados e ignorados. Não há acesso direto a contas Google/Apple/Outlook nem atualização automática de eventos. ICS é texto não criptografado.

Configurações → Transferência entre dispositivos: arquivo .focoenc com AES-256-GCM, salt aleatório 128 bits, IV aleatório 96 bits, PBKDF2-SHA256 600 mil iterações e senha de 12 a 256 caracteres. Sem envio de registros, senha ou chave a servidor. Transfira por meio de sua escolha; senha separada. O arquivo autenticado pode substituir os dados completos após confirmação ou mesclar somente sessões independentes novas com referências existentes; conflitos, ciclos e referências ausentes não são mesclados. Agendas, exclusões e preferências não são combinadas automaticamente. Antes da aplicação, cria cópia local separada; encerre sessão e feche outras janelas. Não há serviço de recuperação de senha, sincronização contínua, criptografia do localStorage ou proteção contra código malicioso no mesmo domínio. Use backup externo e mantenha uma fonte principal de dados. Limites: ICS 2 MB/500 eventos; payload protegido 20 MB. Teste `python tests/exchange.py`. Cache 2.5.0.

## Refinamento gráfico V2.5.1

Ver `docs/AUDITORIA_GRAFICA_V2_5_1.md`. Tokens e materiais canônicos do painelestudos fixados no commit 158c274; escala de 14 tokens aplicada, adaptação de navegação, vidro, tipografia e baixa estimulação. SVG Lucide local mantido. Cache 2.5.1. Teste `python tests/visual.py`.

## Spotify V2.5.2

Na tela Foco, abra Música · Spotify e escolha Carregar player para incorporar a playlist indicada pelo usuário, pelo iframe oficial. Não há requisição ao Spotify por esse painel antes do clique, API key, autoplay solicitado, conexão de conta ou cache de conteúdo externo. O volume e a disponibilidade das faixas pertencem ao Spotify. Sons offline permanecem independentes; abrir o player encerra som local, iniciar som local fecha o player. Fechar o painel, pausar/encerrar a sessão ou navegar para outra tela remove o iframe. A reprodução depende do serviço, rede, conta e navegador; não é tratamento para TDAH. Teste `python tests/spotify.py` simula apenas o iframe externo, não autenticação/reprodução real. Documentação https://developer.spotify.com/documentation/embeds. Cache 2.5.2.

## Minha Jornada V2.6

24 medalhas, seis identidades, cinco missões voluntárias; XP e níveis derivados do histórico, sem bônus ou penalidades. Revisão identificada explicitamente nas novas sessões, não inferida de títulos antigos. Missões consideram novos IDs e criação posterior à aceitação. Preferências locais no backup. Progresso global independente de filtros. Alternativas de início recolhidas; navegação de ajustes por categorias. SVG Lucide 0.456.0 local. Teste `python tests/journey.py`; cache 2.6.0.

## Consolidação V2.6.1

Auditoria operacional em `docs/AUDITORIA_PROFUNDA_V2_6_1.md`. Acesso à sessão em um toque pelo mini-cronômetro, preservação da exibição não numérica fora do Foco, continuidade de teclado e painéis, nomes contextuais em tarefas, cópia dedicada anterior à restauração e retenção por chaves IndexedDB. Nenhuma arte de medalhas modificada. Testes de usabilidade em 12 telas e 5 larguras; cache 2.6.1.

## V2.7 — integração das três telas aprovadas

Hoje, Agenda e Semana REV01 em `assets/js/editorial.js` e `assets/css/editorial.css`. Sem dados fictícios novos, mesma chave de armazenamento, motor semanal e ICS preservados. Testes `python tests/editorial.py`. Cache 2.7.0.

## V2.7.1 — Lote 02 REV02

Rotina, Foco e Concursos integrados à renovação editorial de Hoje, Agenda e Semana. Camadas aprovadas `assets/js/rfc.js` e `assets/css/rfc.css`, sem fixtures, shim ou barra de demonstração no aplicativo. Testes nativos em `tests/rfc.py`; cache 2.7.1.

## V2.7.2 — 12 telas integradas

Lotes 03 e 04 REV02: Ciclos, Revisões, Meus Erros, Progresso, Ajustes e Mais. Motor original, armazenamento nativo, sem dados de demonstração em produção. Teste `python tests/final_editorial.py`. Cache 2.7.2. Categorias de Ajustes e abas de Progresso mantêm os controles anteriores.

## V2.7.3 — Consolidação visual

Correções transversais de tipografia, alvos de toque e navegação contextual. Sem alterações nos motores ou nas artes. Testes `python tests/consolidation.py` e cache 2.7.3.

## V4.0 RC1 — preparação integrada

Candidata baseada em cc723d2. Novos módulos opcionais de preparação, planejamento, aprendizagem, contexto e diagnóstico nas telas nativas. Estado `focoV4` validado no backup existente; sem troca da chave principal, sem dados fictícios no runtime. Nuvem mantém o contrato de snapshots e os limites descritos em docs/cloud-integration.md (não há exclusividade global offline). Atlas REV07 preservado. Cache 4.0-integrado-rc1. Testes adicionais: `python tests/v4_preparation.py`. A branch de revisão não publica; a branch main exige os oito grupos de testes e verificação HTTPS.

## V4.0 RC1 R04 — arte das missões

As 52 missões utilizam as artes fornecidas pelo autor, em WebP transparente de 640×640, armazenadas no próprio aplicativo e no cache offline. O catálogo, os critérios e os registros permanecem inalterados; os SVGs REV07 anteriores foram preservados.

## V4.1 EVOLUÇÃO

Preparação inteligente, busca universal (Ctrl+K), Progresso contextual, aprendizagem e refinamento de etiquetas. A versão de produção preserva as chaves originais e o contrato de backup. Consulte [a auditoria](docs/V41_EVOLUCAO.md).
