# AF01–AF30 — matriz de continuidade (V2.7.3-r4)

Base da auditoria: RELATORIO_AUDITORIA_POS_FO.md, commit publicado d93ebf9d07d5772818575892437ba7343444a149. Base da retomada: 7baaa1609364eb5b149c99dbbb4e1880efec3bf7. A matriz abaixo distingue implementação/teste identificado de execução aprovada. Não constitui homologação.

O workflow 47737584121 confirmou Smoke 37/37 e PWA OK; parou em tests/daily.py linha 30, antes das demais suítes. O commit 3b4524e69cc39b8e6a1dbb1df64c4bfa1b68bd86 acrescenta barreiras de conclusão Web Locks em nove suítes, sem eliminar as asserções. Workflow 47737879797 aberto quando consultado. Novas verificações AF02 e AF27 adicionadas sem substituir os testes anteriores.

| ID | Requisito original | Evidência e estado da candidata |
|---|---|---|
| AF01 | Frações de segundo e arredondamento | Aprovado no escopo automatizado: frações e virada do dia. |
| AF02 | Ajuste de relógio, suspensão, segundo plano e recuperação | Aprovação parcial: relógio monotônico, saltos, recarga, fechamento e congelamento de página aprovados; suspensão/bloqueio físico do SO sem evidência. |
| AF03 | Concorrência, gravações e idempotência | Aprovação no escopo dos ensaios: concorrência de cronômetro e registros manuais, recuperação preventiva, quota, eventos reais de outra aba e exportação aprovados; proteção universal das gravações gerais não comprovada. Gate integral ainda aberto. |
| AF04 | Alocação por dia e recorte adaptativo | Aprovado: alocação por dia e recorte adaptativo, mediana preservada. |
| AF05 | Segundos visíveis e coerentes | Aprovado: segundos visíveis e coerentes. |
| AF06 | Edição do histórico com trilha e ID | Aprovado: edição, ID e cópia anterior. |
| AF07 | Parcela versus sessão integral | Aprovado: duração parcial/integral e confirmação de exclusão. |
| AF08 | CSV completo e filtrado | Aprovado: CSV integral e filtrado. |
| AF09 | Reset explícito da duração personalizada | Aprovado: preferência preservada e reset explícito. |
| AF10 | Duração compartilhada e contextos | Aprovado: duração compartilhada e contextos. |
| AF11 | Prioridade do cronômetro e ações, pensamento e interrupção | Aprovado no escopo automatizado e inspeção visual amostral anterior. |
| AF12 | Foco compacto em 320px | Aprovado no escopo geométrico e inspeção amostral em 320 px. |
| AF13 | Acesso mobile a Progresso e pins | Aprovado: navegação, pins, geometria e rótulo com zoom CSS. |
| AF14 | Agenda manual e sugerida | Aprovado: distinção manual/sugerido. |
| AF15 | Consolidar controles de redução de estímulos | Aprovado: índice de conforto, 16 combinações e acesso a controles originais. |
| AF16 | Exibição do tempo e ambiente, som local e Spotify | Aprovado: navegação bidirecional, opções visuais e áudio independente. |
| AF17 | Agenda estreita, filtros e datas | Aprovado no escopo geométrico e amostral: Agenda estreita e datas. |
| AF18 | Revisões, status e ação contextual | Aprovado no escopo automatizado e visual amostral: revisões. |
| AF19 | Rotina opcional e recuperação | Aprovado no escopo automatizado e visual amostral: rotina opcional. |
| AF20 | Ferramentas de apoio sem ampliação de escopo | Aprovado no escopo do diff e inspeção amostral; sem novos módulos. |
| AF21 | Semântica dos filtros e jornada global | Aprovado no escopo automatizado e amostral: filtros e jornada global. |
| AF22 | Seletores estreitos | Aprovado no escopo geométrico e amostral; truncamento natural de nome longo no select registrado. |
| AF23 | Tipografia e capitalização das datas | Aprovado no escopo automatizado e amostral; fontes e tokens preservados. |
| AF24 | Menu, hover, foco, raias e destaques | Aprovado no escopo das medições AG e inspeção amostral. |
| AF25 | Medalhas e acessibilidade | Aprovação parcial: 24 medalhas, cinco artes, decode, contraste, teclado, árvore de acessibilidade e zoom CSS aprovados; leitor de tela real e zoom nativo sem evidência. |
| AF26 | Recuperação assistida de cópias | Aprovado: listagem e exportação de recuperação local. |
| AF27 | Importação segura com timer ativo | Aprovado: importação segura e não retomada do timer importado. |
| AF28 | Conflitos de dispositivos offline | Aprovação parcial: Cloud Mock 31/31, escolha e recuperação de conflitos offline; serviço real/login de teste separado não ensaiado. |
| AF29 | Desempenho, quota, reinstalação e backup | Aprovação parcial: 5.000 sessões exportadas e recuperadas exatamente em perfil limpo offline; reinstalação física sem evidência. |
| AF30 | Regressão e HTTPS | Regressão 2.553/2.553 aprovada no HEAD 14fa637; integração e 55 hashes HTTPS da candidata bloqueados por validações essenciais pendentes. |

Gate: não integrar na main enquanto qualquer requisito essencial estiver aberto. Não alterar Supabase, dados, artes, fontes, identidade Nanquim ou versão pública. As melhorias propostas precisam de aprovação com evidência, não de contagem artificial. Nenhuma execução de teste com conta real foi feita nesta retomada.


## Continuidade da candidata
- Workflow 47738457368: ainda em execução na consulta inicial desta retomada; não antecipar resultado.
- AF15: índice de conforto na categoria Interface, quatro preferências independentes preservadas; acesso por botão ao controle original, sem novos campos persistidos. Ensaio das 16 combinações e foco dos controles incluído.
- AF16: navegação bidirecional entre o modo numérico e a representação visual original. Som local e Spotify permanecem independentes. Ensaios de navegação e seleção acrescentados.
- As novas verificações ainda dependem de CI; inspeção manual e requisitos de acessibilidade não estão homologados.


## Evidência do workflow 47738800588 — candidata c407846
- Conclusão success: 2.519 verificações numeradas (inclui AF 58/58, UX 101/101, AG 899/899, FO 68/68, cloud mock 28/28), além de PWA OK e caracterização de risco. Nenhuma falha na candidata nessa execução.
- AF13, AF15 e AF16: testes específicos aprovados, inclusive as 16 combinações independentes e preservação de pins.
- AF02: workflow anterior 47738457368 falhou na edição de histórico (linha 76); execução atual passou. A fixação do relógio sintético ao meio-dia civil reduz interferência de eventual virada de dia; os testes de virada já existentes permanecem. A hipótese temporal não constitui diagnóstico definitivo da falha anterior.
- Artefato 16024364207, ZIP 194.861.593 bytes, SHA-256 5eb1dc352dd82339b6eb881d7298b7c664edb1a2ef34840aa98ea7aeb8c311c6; 976 PNGs e 7 JSON, testzip sem erro. Revisão visual amostral de capturas em 320 px: Foco, conforto, Agenda, Revisões, Rotina, Progresso, Jornada, Mais, Interface, Concursos e Ciclos; não inspeção integral de todos os PNGs.
- AF13: captura real revelou quebra da última letra de Progresso em 320 px, sem overflow global. Correção restrita à barra mobile estreita e teste geométrico de linha única, texto normal e maior, a 320/390 px. Revalidar.
- AF11/12/17/18/19/20/21/22/23/24: revisão visual amostral, não auditoria exaustiva de todos os estados. AF22 apresenta truncamento natural em select de concurso longo, nome completo disponível na ficha.
- AF02 suspensão real do SO; AF03 exclusão mútua de gravações gerais e fallback sem Web Locks; AF25 leitor de tela/zoom; AF28 conta real e conflitos interdispositivo; AF29 desempenho/reinstalação; AF30 nova regressão e HTTPS: permanecem limites/controles abertos. Não integrar prematuramente.


## Evidência do workflow 47739945759 — e0c719a
- SUCCESS: 2.523/2.523 verificações numeradas, 22 suítes; PWA OK. AF 62/62, AG 899/899, FO 68/68, UX 101/101, Cloud Mock 28/28. Os quatro novos testes de geometria de Progresso em 320/390 px, texto normal/ampliado, passaram. Artefato 16024604676, SHA-256 informado pelo GitHub c456efda54f0ebb0b6a8721dba10d7135272761ea680af897bd45f58b7dc0dc6.
- AF28: identificado risco de referência local desatualizada após restore da nuvem. Corrigida atualização de afLastRaw após gravação bem-sucedida; nenhum ajuste de banco, política, credenciais ou API Supabase. Testes da primeira edição, reload offline e preservação da cópia em perfil sintético independente acrescentados.
- AF02: incluídos ensaios de fechamento/reabertura de aba com timer ativo, congelamento de página Chromium via CDP e encerramento único com aviso. Não equivalem à suspensão física do sistema operacional.
- AF29: ensaio adicional com 5.000 sessões persistidas, recarga online/offline e invariantes de conteúdo; mantém comparação anterior de 20.000 sessões em memória e falha de quota. Não equivale a reinstalação física ou benchmark em todos os aparelhos.
- Aprovação da nova candidata depende de CI. AF03 gravações gerais concorrentes e fallback; AF25 leitor de tela/zoom; AF28 validação real sem dados pessoais; AF29 reinstalação; AF30 HTTPS permanecem abertos. Main não integrada.


## Nova candidata — AF03 e AF25
- AF03: o fallback anterior executava diretamente sem exclusão mútua. Introduzida transação readwrite IndexedDB em store exclusiva de mutex, sem dados de estudo, compartilhada também pelo caminho Web Locks. Falha de coordenação impede nova ação de cronômetro em vez de executar sem proteção. Cinco ensaios adicionais cobrem abas com capacidades mistas e ambas sem Web Locks. Gravações gerais permanecem com comparação otimista e recuperação de conflito; não se alega atomicidade de todas as gravações.
- AF25: seis ensaios adicionais sobre 24 artigos de medalhas, texto/nome/status, arte decorativa, árvore de acessibilidade, teclado e reflow com zoom CSS 200%. Sem substituição de arte, fonte ou motor. Zoom CSS é aproximação, não zoom nativo; leitor de tela físico ainda não ensaiado.
- Workflow 47741066222 em andamento na consulta inicial; não antecipar aprovação. Nenhuma integração à main. Sem mudanças no Supabase.


## Evidências da retomada — workflows 47741066222 e 47741358535
- 47741066222: SUCCESS, 2.532/2.532 verificações numeradas em 22 suítes, PWA OK; AF 68/68, Cloud Mock 31/31, AG 899/899, FO 68/68, UX 101/101. As nove verificações AF02/28/29 passaram. Artefato 16025164750, 195.503.682 bytes segundo o log. Não equivale a suspensão física do SO, reinstalação física ou serviço Supabase real.
- 47741358535: FAILURE antes de concluir Smoke, linha 23, TypeError ao consultar db.timer.running enquanto db.timer ainda era null após clique. A introdução de IndexedDB adicionou latência assíncrona. Acrescentadas esperas explícitas por início, pausa, retomada e encerramento em Smoke, sem remover ou enfraquecer qualquer asserção. A causa de sincronização é hipótese a confirmar pela nova execução; a falha não é classificada como resolvida antes do CI.
- Cotejo dos testes legados: as nove suítes anteriormente sincronizadas aguardam Web Locks (cujo callback agora inclui a conclusão da transação IndexedDB); PWA já aguarda estados finais. Sem alterações nesses arquivos nesta retomada.
- Nova meta permanece 2.543 verificações. AF03 geral, AF25 leitor de tela/zoom nativo, AF28 serviço real, AF29 reinstalação física e AF30 HTTPS permanecem abertos. Main protegida.


## Diagnóstico do workflow 47742799930
- FAILURE em Smoke linha 23: a espera de 30 segundos pelo cronômetro não foi suficiente; não aumentar timeout nem remover asserções. A hipótese anterior de simples latência não se confirmou.
- O fixture Smoke usava page.set_content em about:blank, com localStorage simulado. IndexedDB requer origem não opaca. O novo mutex depende de IndexedDB; esse ambiente não reproduz as condições suportadas do aplicativo. Alterado somente o ambiente do fixture para uma origem loopback interceptada por Playwright, mantendo HTML inline, os mesmos dois scripts, bloqueio de todas as outras requisições e todas as 37 asserções. Armazenamento nativo efêmero, sem tráfego real ou dados de usuário. A causa deve ser confirmada pela regressão.
- Base aprovada permanece 2.532; meta 2.543; não alterar main até comprovação dos requisitos essenciais. Sem alterações no produto ou Supabase nesta correção.


## Evidência conclusiva automatizada — workflow 47743224242 / 022fe2b
- SUCCESS: 2.543/2.543 verificações numeradas, 22 suítes, PWA OK e caracterização de risco. Smoke 37/37, AF 79/79, AG 899/899, FO 68/68, UX 101/101, Cloud Mock 31/31. Preservada a base 2.532 e a meta atingida sem relaxar asserções.
- Artefato 16026289058: 197.106.576 bytes, SHA-256 fa2f13e80049aad67e2412326f5e6bbf1e62487a0c9ab8076db7f7e22894c355 conferido localmente; 988 entradas (981 PNG e 7 JSON), testzip sem erros. af-captures/checks.json contém os 79 resultados. Os cinco ensaios novos AF03 e seis AF25 constam no JSON.
- AF03: início/encerramento concorrentes, capacidades mistas Web Locks/IndexedDB e ambas sem Web Locks aprovados. Gravação genérica sequencial com estado obsoleto e cópia de recuperação aprovada; não prova atomicidade de todos os caminhos de gravação simultânea. A recomendação original AF03 é crítica: proteger gravações simultâneas sem perda de sessões. Não declarar esse requisito integralmente concluído sem evidência adicional.
- AF25: 24 artigos, cinco artes, nomes/critérios/status, decoração excluída da árvore de acessibilidade, teclado e reflow CSS 200% aprovados. A inspeção amostral da captura medals_zoom200.png (640x8305) mostra medalhas legíveis e foco do filtro visível, mas encontrou quebra de 'Progresso' na barra mobile em zoom CSS 200%. A captura nav_320_large_True.png não apresenta a quebra. Ajuste localizado da regra existente para todos os tamanhos em que a barra esteja visível; a asserção existente de reflow mantém integralmente o predicado anterior e passa a exigir também o texto íntegro do botão. A meta permanece 2.543; nova execução necessária.
- AF02: fechamento, recarga, congelamento de navegador e aviso aprovados; suspensão física e bloqueio de SO não reproduzidos.
- AF28: colisões de perfis independentes offline e recuperação aprovadas com mock; serviço real/login separado não ensaiados. Não se exige exclusão mútua global offline (impossível sem comunicação), mas deve-se preservar revisões e recuperar conflitos.
- AF29: 20.000 registros em memória, 5.000 persistidos, quota, recarga offline, backups e update aprovados no escopo dos testes; reinstalação física não comprovada.
- AF30: HTTPS 55 hashes somente após integração autorizada e aprovação integral; nenhuma publicação efetuada.

### Estado consolidado e limites da aprovação
AF01, AF04–AF10, AF13–AF16, AF26–AF27: testes dirigidos aprovados; AF13 deve ser revalidado após ajuste AF25. AF11–AF12, AF17–AF24: regressões geométricas e inspeção amostral de telas aprovadas no escopo observado; propostas de melhoria não são por si só falhas comprovadas. AF02, AF03, AF25, AF28, AF29: aprovação automatizada parcial, com limites explícitos acima. AF30: bloqueado. Não transformar limites em aprovações nem ampliar escopo para novos módulos; priorizar AF03, validações manuais e a nova regressão.


## Evidência workflow 47744357460 — 930b940
- SUCCESS: 2.543/2.543, AF 79/79, 22 suítes numeradas e PWA OK. A asserção AF25 reforçada de zoom CSS 200% e rótulo Progresso foi aprovada. Artefato 16027421724, 197.109.938 bytes segundo o log. Leitor de tela real e zoom nativo não ensaiados.
- AF03: mantido mutex do cronômetro. A comparação localStorage não é atomicamente ligada à gravação. Para proteger registros de estudo mesmo nessa janela, acrescentada cópia compacta pré-gravação de sessões novas/alteradas, com vínculos disponíveis, no mecanismo local existente. Cópias idênticas ao histórico atual ficam ocultas na interface; divergentes são exportáveis como backup parcial, sem mesclagem automática. Exclusão integral local remove as novas cópias quando confirmada a gravação vazia. Falha de quota impede a gravação primária desprotegida; dados em memória e aviso existente preservados. Há custo adicional de armazenamento proporcional às sessões novas/alteradas; não se alega atomicidade universal ou proteção contra clientes antigos que não utilizam o mecanismo.
- Cinco verificações adicionais: recuperação pré-gravação, interleaving determinístico no armazenamento real do navegador (injeção de leitura obsoleta), recuperação após recarga, exportação exata e falha de quota. A reprodução é injetada, não prova que toda gravação simultânea seja serializada. Meta 2.548; CI pendente. Sem alteração de Supabase, artes, versão ou main.
- Limites ainda abertos: coordenação de todos os caminhos de gravação, suspensão/bloqueio físico, leitor de tela real, serviço remoto real e reinstalação física; homologação HTTPS bloqueada até aprovação integral.


## Evidência workflow 47745523009 — aee2001
- FAILURE no encerramento do fixture de quota AF03, linha 139 de tests/af_priority.py: Page.evaluate TypeError Illegal invocation. Foram concluídas 21 suítes numeradas com 2.464/2.464 verificações e PWA OK; a suíte AF não chegou ao seu resumo final. Os cinco novos predicados AF03 nas linhas 124, 126, 131, 135 e 138 foram ultrapassados sem AssertionError, inclusive download e confronto do ID/91 segundos, e bloqueio de commit sob quota injetada. Isso não equivale à aprovação integral de 2.548.
- Causa provável: a função de limpeza retornava o método nativo Storage.prototype.setItem (resultado da atribuição), sujeito a invocação/serialização indevida por Page.evaluate. Corrigida a limpeza para retornar undefined, restaurar o método nativo e remover o callback de teste. As cinco asserções permanecem literalmente intactas. Nenhuma alteração do aplicativo nesta retomada.
- Base aprovada permanece 2.543/2.543; meta 2.548. AF03 ainda não demonstra atomicidade universal; a cópia preventiva protege sessões no interleaving modelado, sem mesclagem automática. Os demais limites de validação física e serviço real permanecem. Não integrar antes de aprovação integral.


## Evidência workflow 47746193002 — 981c738
- SUCCESS: 2.548/2.548 verificações numeradas em 22 suítes, AF 84/84, AG 899/899, FO 68/68, UX 101/101, Cloud Mock 31/31, PWA OK. Cinco ensaios AF03 aprovados, inclusive recuperação, exportação e quota. Artefato 16028486405, 197.092.561 bytes, SHA-256 informado pelo GitHub 6cb5ea6a719b1c8112794324272d3895e81ebb6433ab1b1ef2fed439673cf47e.
- Cotejo dos caminhos diretos: restauração da nuvem, transferência e cópias PWA ainda gravavam KEY fora da cópia preventiva; atualização PWA regravava o estado em memória antes de confirmar a ausência de outra janela. Aplicado helper local afReplaceLocal com validação, comparação do estado esperado, cópia pré-gravação de sessões novas/alteradas, nova comparação e atualização de afLastRaw. Atualização PWA deixa de regravar o estado e verifica a referência antes/depois da cópia. Sem mudança de Supabase remoto, versão ou arte. Asserções de transferência e nuvem reforçadas com exigência de cópia preventiva, sem eliminar predicados ou aumentar a contagem. Regressão necessária.
- AF03: ainda não se alega atomicidade universal do localStorage; existe janela entre comparação e commit. A proteção de recuperação não substitui a serialização geral. AF02 suspensão/bloqueio de SO, AF25 leitor de tela/zoom nativo, AF28 serviço real e AF29 reinstalação física continuam sem evidência direta. Gate de publicação permanece fechado; não iniciar novas funcionalidades.


## Consolidação da retomada — workflow 47746961660 / 3f1a6088ba8779023ee41a89f41131dc39abd56a
- SUCCESS: 2.548/2.548 verificações numeradas nas 22 suítes, AF 84/84, AG 899/899, FO 68/68, UX 101/101, Cloud Mock 31/31, Exchange 34/34, Update 12/12, Smoke 37/37 e PWA OK. Os predicados reforçados de recuperação nos caminhos diretos passaram. Artefato 16028776422, 197.188.977 bytes, SHA-256 informado pelo GitHub 283f1d406b45e84400b9825aa6847e925884d2be67d530e0d37f497e90f38923. Nesta retomada, metadados/logs conferidos; não alegada nova inspeção local do ZIP.
- Comparação com main d93ebf9d07d5772818575892437ba7343444a149: 19 commits à frente, nenhum atrás antes deste registro documental. Nenhum arquivo de artes, fontes, tokens Nanquim, fundo topográfico ou infraestrutura Supabase no diff; há alterações de comportamento do cliente, CSS de consolidação, service worker, testes, workflows e documentos. Nenhuma intervenção em dados reais.
- A tabela inicial foi atualizada para refletir a evidência aprovada. Os registros históricos abaixo dela permanecem como trilha. Nenhuma nova funcionalidade, ajuste de produto, alteração de teste ou workflow nesta retomada. O presente registro é exclusivamente documental; a evidência executada pertence a 3f1a6088ba8779023ee41a89f41131dc39abd56a, não a um commit posterior.

### Bloqueios e critério de fechamento (sem ampliação de escopo)
| Controle | Ensaio/evidência faltante | Critério de aceitação |
|---|---|---|
| AF02 | Suspensão/bloqueio real em ambiente físico, sessão sintética | Identidade preservada, intervalo tratado explicitamente, nenhuma duplicação nem perda no encerramento. |
| AF03 | Coordenação das gravações gerais em concorrência efetiva | Demonstrar proteção das sessões sob interleavings dos caminhos relevantes, sem perda não recuperável; não confundir recuperação aprovada com atomicidade universal. |
| AF25 | Zoom nativo e leitor de tela real, sem alegar certificação | Nomes, critérios, status e controles anunciados, navegação por teclado e legibilidade a 200%. |
| AF28 | Serviço remoto real em perfil de teste separado, sem dados pessoais e sem modificar Supabase | Preservar revisões e recuperação na escolha de conflitos offline; distinguir mock de autenticação real. |
| AF29 | Reinstalação em perfil de teste isolado | Backup exportável, restauração exata dos registros, identidade e durações; distinguir reinstalação de recarga offline. |
| AF30 | Depois do gate: integração e publicação; tests/live.py intacto | 55/55 SHA-256 HTTPS correspondentes à candidata publicada, teste público e ausência de regressão. |

Gate permanece fechado. Não iniciar melhorias opcionais, não criar rodadas de código sem defeito demonstrado e não reduzir os critérios para declarar aprovação. Os testes físicos e do serviço real exigem ambiente isolado apropriado e não foram executados nesta sessão. Não há autorização para usar a conta ou os dados reais como fixture. Main preservada; nenhuma publicação efetuada.


## Retomada do HEAD documental c363ba4 — workflow 47747868636
- SUCCESS: 2.548/2.548 em 22 suítes, AF 84/84, AG 899/899, FO 68/68, UX 101/101, Cloud Mock 31/31, Exchange 34/34, Update 12/12 e PWA OK. Artefato 16029375229, 197.072.153 bytes, SHA-256 informado pelo GitHub ddb699ca35d89c754c97f74b95565aaef78f8e98f83355633c8e9b3d7fef2d60. HEAD exclusivamente documental validado; main d93ebf9 intacta.
- Dois ensaios dirigidos aos requisitos ainda abertos, sem mudar o aplicativo: AF03 três rodadas de submissões manuais concorrentes reais em duas abas (apenas eventos storage suprimidos, nenhum método de armazenamento substituído), verificando seis registros distintos, duração exata e recuperação; AF29 exportação real de 5.000 sessões, fechamento do perfil anterior, instalação do service worker em perfil novo, importação do arquivo exportado e recarga offline com igualdade integral das sessões e configurações. Evidências JSON próprias; não usar a recuperação injetada como substituto do primeiro ensaio nem perfil novo como equivalente a desinstalação física. Meta 2.550, CI pendente. Não eliminar nem flexibilizar as 2.548 asserções anteriores.
- AF03 não será declarado universalmente atômico, ainda que a recuperação das seis sessões passe. AF29 perfil limpo não equivale à reinstalação no SO. AF02, AF25 e AF28 dependem dos ambientes isolados indicados no gate. Nenhuma integração até evidências suficientes.


## Evidência workflow 47748832942 — a7154810
- SUCCESS: 2.550/2.550 verificações em 22 suítes, AF 86/86, AG 899/899, FO 68/68, Cloud Mock 31/31 e PWA OK. Preservadas as 2.548 asserções anteriores. Artefato 16029776381, 197.110.600 bytes, 990 entradas, testzip sem erros; SHA-256 conferido localmente 2d3ba9ea4871438eb91314c86557b7a514f6392b74249319677187f9196e7371.
- JSON af03-native-concurrency: três rodadas, seis IDs únicos, 1.260 segundos recuperáveis; três sessões (540 segundos) no histórico principal e três (720 segundos) nas cópias. Não houve perda irrecuperável no cenário, mas não houve integração automática de todas as sessões ao histórico. Não declarar atomicidade geral.
- JSON af29-profile-recovery: 5.000 sessões, 300.000 segundos, IDs large-0 a large-4999, igualdade exata, offline true. Recuperação em perfil limpo aprovada; reinstalação física continua não ensaiada. checks.json contém 86 resultados.
- Lacuna AF03 identificada no código: após quota impedir cópia e commit, listener storage e afTimerFresh podiam substituir a única versão ainda em memória por estado externo, antes de o usuário exportar. Proteção localizada conserva estado não gravado, rejeita evento obsoleto (comparando o valor atual ao evento) e cancela ação de cronômetro que encontraria estado externo. Três asserções adicionais com quota injetada e evento storage nativo de outra aba, verificação do cronômetro e exportação JSON. Meta 2.553; CI pendente. Sem alteração de dados reais, Supabase, artes, identidade ou versão. Não ampliar escopo.
- Gate: AF02 suspensão física, AF25 leitor de tela/zoom nativo, AF28 serviço real, AF29 reinstalação física e AF30 HTTPS continuam pendentes. AF03 preservação em concorrência aprovada no cenário executado; nova proteção de quota aguarda revalidação.


## Parecer de finalização da fase automatizada — 14fa637 / 47749781423
- SUCCESS: 2.553/2.553 verificações numeradas, 22 suítes, AF 89/89, AG 899/899, FO 68/68, UX 101/101, Cloud Mock 31/31, Exchange 34/34, Update 12/12, Smoke 37/37, PWA OK. Os três novos ensaios AF03 de quota/evento storage real, proteção de estado e exportação passaram. Todas as 2.550 anteriores preservadas.
- Artefato 16030375208: 196.991.005 bytes, 990 entradas (981 PNG, 9 JSON), testzip sem erros. SHA-256 conferido localmente 4f0dd965029e5767062b36dc128b120b75cdbbe3b2b442b3056d017903bed66a, idêntico ao digest GitHub. checks.json: 89 resultados. af03-native-concurrency.json: três rodadas, seis IDs únicos, 1.260 segundos recuperáveis; três no histórico principal (600 s) e três nas cópias (660 s). Valores desta execução, não os do workflow anterior. af29-profile-recovery.json: 5.000 sessões, 300.000 s, large-0 a large-4999, exact_sessions true e offline true.
- Confronto com RELATORIO_AUDITORIA_POS_FO.md: AF03 exige proteção das gravações simultâneas e idempotência sem perda de sessões; a evidência confirma isso nos cenários exercitados, inclusive recuperação, não prova serialização universal nem retorno automático de todas as sessões ao histórico. AF28 distingue login real dos mocks. A validação automatizada não substitui ensaios físicos. Não reduzir gate nem ampliar escopo.
- Impedimentos externos verificados: Chromium local instalado, mas navegação até servidor HTTP loopback de teste falhou com ERR_BLOCKED_BY_ADMINISTRATOR; ambiente de execução não expõe /sys/power e não dispõe de leitor de tela Orca no PATH. Nenhum perfil físico com a candidata e leitor de tela real disponibilizado. Nenhuma conta de teste isolada para serviço remoto real disponibilizada nesta sessão; nenhum acesso ou alteração em dados reais do Supabase efetuado. Esses impedimentos não são falhas do aplicativo. Não contornar política do ambiente.
- Decisão de congelamento: nenhuma nova modificação funcional, nenhum teste novo e nenhuma alteração de asserção nesta retomada. Somente atualização de evidências e critérios de execução externa. A aprovação executada pertence ao HEAD funcional 14fa637ca222064a263599748b3dd523e780ca64. Não exigir nova regressão apenas para aumentar a contagem. A eventual execução automática de CI do commit documental não altera o resultado comprovado.
- Comparação antes deste registro: main d93ebf9d07d5772818575892437ba7343444a149 preservada, 22 commits à frente; sem arquivos de artes, fontes, tokens Nanquim, fundo topográfico ou infraestrutura Supabase alterados. Nenhuma integração ou publicação realizada. tests/live.py inalterado.

### Roteiro estritamente necessário para fechamento externo
Executar a candidata exata 14fa637 em ambiente de teste separado, jamais sobre histórico pessoal. Registrar SHA, navegador/SO, passos, resultado e evidência. Não utilizar a publicação atual como substituto da candidata.
- AF02: iniciar sessão sintética em modo livre, anotar ID/tempo, bloquear e desbloquear SO, suspender e retomar; finalizar uma vez. Confirmar ID único, intervalo tratado explicitamente e aviso de revisão quando necessário, sem perda ou duplicação.
- AF03: os ensaios nativos e de quota passaram; se exigida proteção integral nos demais caminhos relevantes, exercitar registro/encerramento simultâneo e restauração/transferência concorrentes em duas abas, conferir IDs e durações no histórico principal e nas cópias exportadas. Nenhuma perda irrecuperável, nenhuma duplicação. Não classificar recuperação como atomicidade universal.
- AF25: em navegador real a 200% de zoom, com leitor de tela (por exemplo NVDA), navegar por teclado pelos filtros e coleção de medalhas, conferir anúncio de nome, critério e status dos 24 artigos e acesso aos controles, sem afirmar certificação geral. Conservar artes.
- AF28: somente com conta dedicada de teste autorizada, dois perfis separados, registros sintéticos; desconectar ambos, produzir revisões distintas, reconectar, comparar conflito, escolher versão e exportar cópia anterior. Confirmar IDs/durações e isolamento. Nenhuma mudança de schema, política, credencial ou dado pessoal.
- AF29: no perfil exclusivo de teste, exportar JSON e conferir contagem/IDs/durações, desinstalar e reinstalar a PWA, restaurar arquivo se necessário, recarregar offline e confrontar dados. Não limpar armazenamento do perfil pessoal.
- AF30: somente após evidências suficientes dos controles precedentes, integrar a candidata aprovada à main sem reescrever histórico; workflow Pages deve aprovar regressão e tests/live.py deve comprovar 55/55 SHA-256 HTTPS e funcionamento público offline. Não homologar a candidata comparando-a com a versão antiga publicada.

**Parecer:** fase automatizada encerrada com aprovação comprovada de 2.553/2.553. Homologação integral AF01–AF30 e publicação bloqueadas pela ausência das evidências externas e pela limitação da demonstração geral AF03. Nenhuma nova rodada especulativa de desenvolvimento autorizada. A aprovação dos testes não é autorização para publicar antes do gate.


## Alteração visual solicitada — preparação isolada
- Base 08b1bc77778b7658aa585cadadef4b3c5fb9bade; 2.553 verificações comprovadas, workflow 47750970563. Nova ramificação r4-identidades-artes: somente substituição dos ícones das seis identidades por artes WebP originais, preservando regras, XP, seleção, medalhas, missões, dados, versão e Supabase.
- Transferência das seis imagens originais ainda pendente. NÃO executar publicação nem integrar esta ramificação enquanto os arquivos não forem carregados e a regressão aprovada. SHA-256 individuais exigidos por tests/journey.py e tests/live.py; cache offline passa a incluir as seis imagens; meta 2.557 verificações numeradas, 61 hashes HTTPS (55 anteriores + 6). Sem redução de asserções. A homologação AF externa permanece obrigatória antes da main. Nenhuma especialização nova introduzida nesta alteração.


## Ampliação visual e seis especializações — solicitação posterior do usuário
- Branch isolada r4-especializacoes-artes a partir de 84df4c93ffb1cb8a802b6408b8ea8bd246eb0176. Seis identidades originais já enviadas pelo usuário; mantidas as 24 medalhas, seis identidades, XP, missões, preferências, Nanquim, versão, dados e Supabase. O catálogo de medalhas abre completo, mapa apresenta galerias de identidades/medalhas/especializações e atalhos funcionais; modo sem artes respeitado. Gamificação continua optativa.
- Seis especializações calculadas sem armazenamento novo: Foco profundo (uma sessão >=3600s); Constância (4 dias distintos numa janela de 7 dias inclusive); Multidisciplinar (3 tópicos não vazios no mesmo dia); Memória ativa (10 revisões explicitamente classificadas); Recomeço (retorno após 7 dias completos sem estudar, sem incentivo a ausências); Equilíbrio (estudo e revisão explicitamente classificados no mesmo dia). Alocação real por dia, deduplicação, recálculo pelo histórico, sem XP extra, sem prazo ou penalidade. Novas artes WebP originais de 1254×1254. Upload binário ainda pendente. Cache e hashes estendidos (55 + 6 identidades + 6 especializações = 67). Ensaios novos sem retirar asserções, CI pendente. Não publicar antes do gate AF essencial.


## Conferência e regressão das artes — 1041424
- 12/12 WebP conferidos byte por byte no GitHub contra os SHA-256 registrados; todos 1254×1254 com indicador de canal alfa. Cache inclui os 12 arquivos; verificador HTTPS contém 67 caminhos únicos (55+6+6), sem retirar caminhos originais. Upload concluído.
- Workflow 47864816663 / 84df4c9 SUCCESS: 2.557/2.557, Jornada 60/60, AF 89/89, AG 899/899, Cloud Mock 31/31, PWA OK. Preservadas as 2.553 anteriores.
- Workflow 47866349782 / 1041424 FAILURE: Smoke 37/37, daily 28/28, environment 30/30 e PWA OK. Em tests/rewards.py:97 o seletor genérico #rewardProgress [role=progressbar] tornou-se ambíguo com as seis barras novas. O próprio log confirma o valor esperado 11 na barra XP com rótulo acessível original. Corrigido exclusivamente o seletor para identificar a barra XP pelo papel, classe e rótulo; comparação com 11 preservada, nenhum teste retirado ou flexibilizado. Nenhuma mudança funcional nesta retomada. Regressão integral necessária. Meta prevista 2.577 (2.557 + 15 novos checks + 5 larguras da nova seção); não declarar aprovada antes do log.
- Gate AF02/03/25/28/29 ainda depende das evidências essenciais já registradas; AF30 integração e 67 hashes HTTPS bloqueados. As 24 medalhas originais permanecem; troca futura não incluída nesta candidata. Main d93ebf9 preservada.


## Correção comprovada e controle de execuções — workflow 47873131954
- FAILURE em tests/journey.py:33, Page.evaluate TypeError Cannot read properties of null (reading 'filter'). O teste de XP corrigido passou (Rewards 33/33); Smoke 37/37, daily 28/28, environment 30/30, Update 12/12, Adaptive 39/39, Exchange 34/34, Visual 106/106 e Spotify 17/17 aprovados nesse run. A inicialização terminava em atribuição de função; Playwright interpretava o resultado como função a invocar, passando null, antes das asserções das especializações. A inicialização passa a usar função com corpo e retorno undefined. Nenhuma asserção ou lógica de especialização alterada. Base comprovada 2.557; meta 2.577 ainda pendente.
- Exclusivamente por autorização expressa, job pontual de cancelamento do run obsoleto 47865570834 (workflow 443597227, branch r4-especializacoes-artes, SHA 9baaa7a), condicionado ao push a partir de 4f1ebcc. Antes de solicitar cancelamento, valida todos os identificadores; se já concluído, não altera o run. Permissão actions:write restrita ao job pontual; regressão mantém contents:read. O cancelamento depende de execução e resposta do GitHub, não é declarado concluído antecipadamente. Concorrência futura por workflow e branch, cancel-in-progress true, timeout 30 min no job de regressão para evitar execuções indefinidas. Nenhuma suíte removida. Não cancelar outras ramificações.
- Doze artes SHA-256 conferidas, nenhuma mudança de aplicativo, dados, Supabase, Nanquim ou imagens. Gate AF externo permanece; main e 67 hashes HTTPS bloqueados até aprovação.


## Homologação simplificada — 07/12/2026
- Candidata funcional congelada: b72b4f0bd56307fd07840ffd5f5fffacb0c66fe7, workflow 47875684487, SUCCESS. Logs conferidos: 2.577/2.577 verificações numeradas em 22 suítes, Jornada 80/80, AF 89/89, AG 899/899, Cloud Mock 31/31 e PWA OK. Testes de SHA-256 das 12 artes executados pela suíte Jornada, sem alteração posterior das artes. Cancelamento do run 47865570834 confirmado.
- Evidência visual externa fornecida pelo usuário: três capturas do ambiente local de teste Windows/Chrome, origem 127.0.0.1:54941, sem conta de nuvem conectada. Verificadas as cinco abas, identidade Origem destacada, seis identidades coloridas, seis especializações com critérios e barras, catálogo com artes antigas das medalhas e contadores iniciais. Isso comprova apresentação local e carregamento das artes, não execução física dos demais controles. Não incluir capturas pessoais no repositório público.
- O usuário solicitou expressamente homologação simplificada, sem desligamento, reinicialização, suspensão, bloqueio do computador ou desinstalação. Não exigir essas operações. Manter somente ensaios normais, em perfil de teste e com registros sintéticos. Não utilizar conta pessoal, não limpar armazenamento, não modificar Supabase.
- AF02: testes automatizados aprovados; suspensão/bloqueio físico não executados por opção do usuário. AF03: recuperação concorrente e proteção de quota comprovadas nos cenários automatizados; proteção geral não integralmente demonstrada. AF25: visual local confirmado, árvore de acessibilidade/teclado/zoom CSS automatizados aprovados; leitor de tela real e zoom nativo não comprovados. AF28: Cloud Mock aprovado; serviço remoto real em perfil isolado não ensaiado. AF29: recuperação exata de 5.000 sessões em perfil novo offline comprovada; desinstalação/reinstalação física não executada por opção do usuário. AF30: 67 caminhos preparados para verificação pública, ainda não homologados.
- Próximo ensaio funcional opcional no perfil local: registro sintético de 60 minutos líquidos, confirmação de 60 XP adicionais e especialização Foco profundo, recarga normal e conferência da persistência. Não confundir registro sintético com estudo real. Não exigir novo ciclo automatizado sem defeito comprovado.
- Parecer: aprovação automatizada e visual local; homologação simplificada com ressalvas explícitas, não aprovação integral dos controles físicos e externos. Não interpretar dispensa de operações invasivas como autorização automática de merge/publicação ou como comprovação dos requisitos não ensaiados. Main d93ebf9d07d5772818575892437ba7343444a149 preservada. Publicação depende de fechamento dos critérios ou autorização expressa do usuário para aceitar os limites residuais; depois executar o gate 67/67 HTTPS. Registro exclusivamente documental, sem alteração funcional e sem necessidade de reexecutar regressão.


### Validação funcional local — 07/12/2026
- Evidências: duas capturas enviadas pelo usuário após o ensaio sintético, no ambiente local de teste Windows/Chrome, com dados locais. Mapa: 60 XP, nível 1, faltam 40 XP para Explorador, duas sessões, um dia distinto, quatro de 24 medalhas e uma de seis especializações. Aba Especializações: Foco profundo Conquistada, 60/60 min; Constância 1/4 dias, demais critérios em zero. O usuário relatou que os valores permanecem após F5. Aprovação da apresentação funcional e persistência no cenário relatado; não se alega inspeção independente do banco local ou de cada duração individual. Registros sintéticos não devem ser importados para a conta pessoal.
- Concluído o roteiro simplificado de utilização solicitado, sem suspensão, bloqueio, reinicialização, desinstalação, acesso à conta pessoal ou alterações de código. Mantidas 2.577 verificações comprovadas no commit funcional b72b4f0bd56307fd07840ffd5f5fffacb0c66fe7, doze artes e parecer com ressalvas acima. Permanecem sem comprovação integral os cenários físicos/externos AF02/03/25/28/29. Publicação e verificação pública 67/67 dependem de aceitação explícita dessas ressalvas ou fechamento dos controles. Não registrar aprovação integral inexistente.


### Autorização expressa de publicação — 07/12/2026
O proprietário autorizou a publicação oficial com homologação simplificada, aceitando expressamente as limitações residuais AF02/03/25/28/29 registradas. Nenhuma validação física adicional ou intervenção no computador será exigida. Esta aceitação não converte ensaios não realizados em aprovação integral. A evidência funcional permanece vinculada a b72b4f0bd56307fd07840ffd5f5fffacb0c66fe7 e workflow 47875684487 (2.577/2.577; Jornada 80/80; AF 89/89; 12 artes originais), com validação visual e funcional local relatada. A main anterior d93ebf9d07d5772818575892437ba7343444a149 é ancestral da candidata 35cd3b841bf07a506f775eed552ebf9cc19fac7c; integração por avanço linear, sem reescrever histórico. Preservar os dados, Supabase, Nanquim, todas as asserções e 24 medalhas existentes. O workflow Pages executará novamente a regressão obrigatória de publicação, seguido de deploy e tests/live.py para os 67 hashes HTTPS; nenhum hash público será declarado aprovado até evidência do workflow. Este commit altera somente a documentação de autorização.
