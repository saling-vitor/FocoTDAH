# V7.3.1 Intentio · Focu — Cores do álbum e vidro musical

- O mini-player e o menu de música adotam uma nuance extraída localmente da capa da faixa ativa, aplicada com moderação a bordas, progresso, controles e seleção da playlist.
- Glassmorphism com blur e translucidez no mini-player de iPhone/iPad, na navegação móvel, na biblioteca e no toca-discos lateral; mantém área segura, contraste e fallback sem transparência.
- A extração da cor usa a capa já exibida pelo app; nenhum pixel, histórico ou dado pessoal é enviado ou armazenado. Reprodução, playlists e dados de estudo não mudam.

# V7.3 Intentio · Focu — Música própria

- Sai o Spotify; entram as suas playlists, tocadas pelo próprio app, sem conta de música, sem Premium e sem anúncio.
- As faixas ficam num acervo particular na Cloudflare (R2). Só toca para quem está logado na nuvem do Intentio e liberado; os links expiram em 6 horas.
- Toca online, por streaming: nada fica guardado no aparelho. Cada pasta do acervo é uma playlist; capa.jpg dentro da pasta vira a capa, ou o app desenha uma em gravura.
- Capas: a capa embutida em cada música (MP3 ou M4A) aparece no vinil, no mini player, na biblioteca e na tela bloqueada. Playlist sem capa.jpg usa a capa da primeira faixa; sem nenhuma, o app desenha uma em gravura.
- Toca-discos do menu com o vinil que gira enquanto toca. No celular e no tablet, mini player acima da barra de baixo, em todas as telas, com barra de progresso.
- Biblioteca: o número do arquivo some do nome quando só repete a ordem; playlists longas mostram 20 faixas por vez, com "Mostrar mais"; o botão "‹ Playlists" volta para a escolha da playlist em qualquer aparelho.
- iPhone e iPad: tocar numa faixa da lista não pula mais para outra (o Safari avisava um fim de faixa falso na troca).
- Mesmos lugares de sempre: toca-discos no pé do menu, cartão Música no Foco (agora com as capas das playlists) e a Biblioteca com as faixas da playlist e todas as playlists.
- Volume lembrado, entrada e saída suaves, troca de faixa automática, faixa única em repetição, controles na tela bloqueada e no fone.
- "Tocar junto com o foco" continua nos Ajustes: começa com o estudo, para na pausa e no fim. No aviso do fim da sessão, a música abaixa e volta.

# V7.2 Intentio · Focu — Central inteligente de concursos (INTENTIO V4)

- Concursos: painel "Melhor próximo estudo" com até três sugestões e o botão "Por quê?", que mostra cada parcela da pontuação (peso × 6, lacuna, desempenho com 10+ questões, erros abertos, revisão de hoje, prova em 30 dias, incidência e aproveitamento confirmado). Estratégias Equilíbrio, Questões, Revisão e Energia baixa; sessões de 5, 15, 25 ou 50 min. A pontuação é prioridade, não chance de aprovação.
- Assuntos: página própria no Edital, com concurso ativo, resumo (peso visto, peso dominado, acertos), busca, filtros por matéria, situação e diagnóstico (revisão, erros, acerto abaixo de 70%, poucas questões, peso alto), ordenação, expandir/recolher e carregamento de 24 em 24.
- Seleção individual, por matéria ou de todos os resultados; peso, situação e matéria em lote; exclusão múltipla com confirmação. Sessões, erros, tarefas e ciclos dos assuntos excluídos ficam no histórico, só desvinculados. Nada em lote com sessão aberta; tudo pode ser desfeito.
- Cores por matéria (paleta de 12 cores terrosas) e cor própria por assunto, com "Restaurar cor automática". A cor acompanha o assunto no relevo, na lista, no Hoje, no Foco e nas tarefas.
- Em comum: motor local (sem IA externa) que reconhece leis, normas ABNT, siglas e conceitos escritos de formas diferentes, com as classes Forte candidato, Provável, Parcial e Atenção ao recorte. Você decide: Mesmo conteúdo, Apenas parte ou Não corresponde, ou cria um vínculo manual. Núcleos de estudo, Sem correspondência e um laboratório para testar duas descrições. Uma decisão perde a validade se o texto do assunto mudar.
- Nada é copiado entre editais: acertos, domínio, peso e sessões ficam no concurso de origem. O placar deixou de espelhar questões em assuntos de mesmo nome, e o edital colado não herda progresso de outro concurso.
- Cidade: "Do mapa à ação". Caminho: capacidade livre até a prova contra a necessidade estimada (75 min por assunto novo, 35 por visto, até 366 dias). Raio-X: os cinco piores assuntos com 10+ questões. Erros: ciclo de recuperação com revisão de 15 min sem duplicar. Questões: evidência por amostra (0, 1–9, 10+).
- As cores e decisões da V4 anterior são migradas automaticamente; os dados antigos não são apagados.
- Assuntos ganhou lugar próprio no menu lateral e na barra do celular.
- Em comum reorganizado: os números do topo são as abas (Para conferir, Decididos, Núcleos, Sem correspondência), concursos em chips, pares em linhas enxutas e a explicação do motor numa nota no rodapé. Núcleos com os mesmos assuntos aparecem uma vez só.
- Raio-X: peso e nota mínima aceitam quantas casas decimais precisar (0,75; 4,125; 52,75).
- Caminho: Pagamento deixou de ser etapa; o prazo do boleto continua indo para a Agenda.
- Placa do Foco com a obra: o andaime e a lona ficam dentro da janela da moldura quando pausa, e o aprendiz fica na frente, sem cortar o braço do martelo.

# V7.1 Intentio · Focu

- Botão de 90 min (Marco) no Foco, no Hoje e nos Ajustes, junto dos outros tempos, numa linha só.
- Foco de 50 minutos com a obra na placa: o fundo azul virou roxo, combinando com a moldura e os botões.
- Com a Obra na placa ligada, os botões de tempo usam ícones de construção (casa, casa com chaminé, sobrado, edifício e marco). Desligada, voltam a vela, a lanterna, a fogueira, o farol e o sol.
- Teste de interface com relógio fixo num dia útil, para não depender da hora em que roda.

# V7.0 Intentio · Focu

- Atualização em cache novo: as publicações de hoje usavam o mesmo nome de cache, então um aparelho podia misturar o estilo antigo com o código novo (medalhas cortadas, vitrine torta). Agora cada versão instala num cache próprio e entra inteira.
- Medalhas cortadas e com fundo escuro (vitrine, marcos do concurso, especializações): o botão novo da nuvem usava o mesmo marcador das medalhas de especialização, e ao atualizar o estado da nuvem trocava o fundo delas. Os dois foram separados.
- Toda medalha conquistada aberta numa janela (marcos do concurso, ofícios, missões guardadas e as demais) vira moeda, com a borda e o verso com as informações, como a do perfil.
- Spotify no iPad e no celular: tocar procura primeiro o app do Spotify do próprio aparelho, em vez de mandar a música para o computador que estava ativo. Para tocar em outro lugar, use Escolher aparelho; a escolha é respeitada.
- Vitrine: tocar numa medalha abre a moeda dela (frente, verso com a data e as informações) com o botão "Trocar por outra"; o lugar vazio continua abrindo a escolha.
- Medalhas que faltam ficam cinza e se enchem de cor conforme o progresso também no Mapa, nas Missões (grade, missão em andamento e janela) e nas três mais próximas das Conquistas. Sem progresso, ficam inteiras em cinza.
- Tudo da V6.9 abaixo.

# V6.9 Intentio · Focu

- Cidade do Edital (Edital → Cidade): cada matéria é um bairro e cada assunto um lote. O prédio cresce com o domínio (lote vazio, casa, sobrado, edifício, e o marco do bairro para o dominado de maior peso). Revisão vencida desbota a fachada; erro em aberto racha a parede. Tocar num prédio mostra sessões, minutos, questões e o botão de estudar.
- Rua de hoje: cada sessão do dia vira um prédio do tamanho do tempo, na cor da matéria.
- Canteiro na placa do Foco: o prédio do assunto sobe do risco à gravura e à cor durante a sessão; pausado, fica de andaime com lona e o aprendiz para de bater. A duração escolhe o prédio (casa, sobrado, edifício, marco). Nos Ajustes, em Ritmo e foco, a chave "Obra na placa" volta à vela, fogueira e farol.
- Praça dos marcos: nove tipologias liberadas por medalhas reais (farol, biblioteca, observatório, torre do relógio, casa de saúde, ponte, plenário, oficina, matriz). Tocar mostra a medalha que falta e o progresso.
- Obra do mês: um monumento por mês, pronto aos 20 dias com a meta mínima, sem exigir sequência. Os meses fechados entram na praça.
- Capas que já tinham sido vistas apareciam antigas no computador e no iPad: o cache das artes foi renovado, então todas as capas novas aparecem em todos os aparelhos.
- Capa de Hoje no celular reenquadrada: o chão e a base dos prédios ficam acima do texto, sem parecer que flutuam; a casa na serra perdeu o círculo escuro do céu.
- Nuvem: o app confere a nuvem ao abrir, ao voltar para ele e a cada 20 segundos (antes, só a cada 45). Quando os dois aparelhos mudaram coisas diferentes, as alterações são juntadas sozinhas, registro por registro; a escolha só aparece se o mesmo campo mudou dos dois lados. Um aparelho vazio nunca sobrescreve a nuvem com dados, e uma nuvem vazia recebe os dados do aparelho.
- Edital → Concursos: cada matéria virou um bloco com resumo (assuntos, % visto, dominados, peso); abre ao tocar, mostra 10 assuntos e "Mostrar mais". A busca e o filtro abrem as matérias com resultado.
- Em comum: blocos por matéria, começando pelos que se repetem, com "Só os que se repetem" ou "Todos".
- Cidade em vistas (Bairros, Rua de hoje, Praça, Temporada, Obra do mês). Lotes em linhas que cabem na largura, bairros recolhíveis com resumo e o filtro "Só o que pede atenção".
- Hoje: títulos longos de assunto encolhem; em lei e norma, o número fica no título e a ementa vira a linha de baixo.
- Nuvem à vista: no celular e no iPad, um botão de nuvem no topo mostra o estado (verde em dia, âmbar esperando envio, vermelho com erro) e sincroniza ao tocar. No computador, o ícone da nuvem no pé do menu fica verde quando está tudo em dia.
- Perfil no celular e no iPad: o botão abre um cartão com a identidade, nível, tempo, conquistas e a nuvem, e daí "Abrir perfil".
- Vitrine: cada lugar tem a mesma altura, e a prateleira fica alinhada com ou sem medalha. Medalhas de missões guardadas também podem ir para a vitrine, e abrem como moeda com verso, como as outras.
- Semana: blocos sem contorno aceso; a cor fica só num filete à esquerda.
- Temporada do edital: sete desafios calculados dos dados (edital colado, 5 assuntos vistos, primeira prova anterior, metade vista, revisões em dia, simulado com tempo, véspera calma), com metas de data até a prova. O marco do órgão ganha cor a cada desafio.

# V6.8 Intentio · Focu

- Todas as capas foram repintadas no mesmo motor das medalhas: 32 órgãos, 18 identidades e as 4 ilustrações das telas.
- Cada capa tem um enquadramento próprio para computador, iPad e celular; as miniaturas usam o quadro do celular, com o emblema no meio.
- As 10 capas de Hoje foram pintadas em camadas (terreno e emblema com céu transparente, janelas que acendem à noite), com quadro largo e quadro de celular.
- Capa de Hoje sem dia e noite: cada uma tem o seu movimento (o farol gira a luz, o barco navega, a fogueira solta faíscas, a lanterna balança, a lua e o planeta flutuam, as janelas da cidade e do observatório acendem, a fumaça sobe da casa na serra, a areia corre nas dunas). O ajuste passou a se chamar Capa animada.
- As camadas da capa de Hoje aparecem todas juntas, já prontas, sem surgir aos pedaços.
- Selo da banca legível, flâmula dos dias no estilo gravura e prateleira contínua.
- Datas do caminho: opção "Este edital não tem prova de títulos", que tira a etapa do caminho daquele concurso.
- Nomeação e posse deixou de ser etapa: aparece no fim do caminho como o objetivo, sem data, sem aviso e sem contar no progresso.

# V6.7 Intentio · Focu

- A medalha que inclinava com a luz saiu por completo.
- Raridade no metal: comum em latão fosco, rara com halo prateado e brilho frio, lendária dourada que pulsa e solta faíscas.
- A conquista que falta aparece em gravura cinza e se enche de cor de baixo para cima conforme o progresso.
- Coleção, missões e vitrine em prateleiras de madeira e latão.
- Verso cunhado: ao tocar na medalha conquistada ela sobe de leve, gira devagar como uma moeda com espessura e mostra as costas em latão polido, com a moldura em relevo, o selo, a data, o número na coleção e as horas de estudo. As datas passam a ser guardadas a partir desta versão.
- Momento da conquista: a tela escurece, a medalha cai em foco, estala e solta faíscas.
- Miniaturas com anel da raridade e nível das especializações.
- Capas fixas: sombra do título no tom do órgão, grão de papel, aproximação lenta, faixa de luz e poeira dourada; selo do concurso; flâmula com os dias até a prova; retrato da identidade no Mapa e no Hoje.
- Moldura da campanha por ato: latão, bronze, prata, ouro e ouro vivo.

# V6.6 Intentio · Focu

- Capa viva nas capas de Hoje: o céu segue a hora, com sol, lua na fase real, estrelas e nuvens. À noite o terreno escurece e fogo, farol, lanterna e janelas acendem. Nas Dunas, a linha dourada acompanha a meta e passa uma estrela cadente quando ela é batida.
- As dez capas de Hoje redesenhadas do zero em camadas, para o dia e a noite: Dunas, Travessia, Farol, Fogueira, Lanterna, Lua, Órbita, Cidade, Observatório e Casa na serra (Compasso saiu). Montanhas, prédios e objetos assentados no chão, sem vãos.
- Concursos, campanha e identidades voltam ao desenho fixo de antes; a moldura de latão da campanha continua.
- Pé do menu Toca-discos.
- Hoje 2: o tempo acompanha a cabeça, o edital aparece no topo quando falta colar e o porquê da sugestão.
- Conquistas com raridade: comum, rara e lendária.
- Ofícios (Leitor, Resolvedor, Revisor) e constância sem corrente.
- Campanha do concurso em cinco atos, com recompensas.
- Relatório da prova no Raio-X: erros por motivo, plano de sete dias e envio aos Meus Erros.
- Colar edital lê peso, dificuldade, frequência na banca e situação de cada assunto, e a prévia deixa ajustar tudo antes de confirmar.
- Avisos com o app fechado (precisa da função na nuvem: docs/AVISOS.md).
- Segunda linha do nome: Focu.
- Ajustes finos: janelas largas ocupam a tela inteira no celular; medalha do perfil abre sozinha (troca pelo botão); marcos do concurso abrem em cartão; siglas dos concursos na tabela Em comum; pé do menu na lateral estreita do iPad; "25 min" sem quebrar linha; teste de notificação pela nuvem. Sem miniaturas de capa nos botões de concurso e na próxima prova.

# V6.5 Intentio

- Painéis de Hoje voltam a ter fundo; capa de Hoje mais baixa no computador.
- Medalha que responde à luz: inclina, o brilho corre pelo metal, respira sozinha quando parada e, no iPhone e no iPad, segue a inclinação do aparelho depois do primeiro toque.

# V6.4 Intentio

- Aviso do fim da sessão: som novo, muito mais alto, com três volumes, repetição até tocar na tela e pausa do Spotify enquanto toca.
- Hoje com uma pergunta só: tempo e cabeça escolhem o próximo estudo e explicam o porquê; volta curta depois de dias fora; menos quadros e capa com a luz da hora.
- Edital vivo: cole o texto como veio; o app separa matérias, assuntos e prazos e aproveita o que já foi estudado.
- Em comum: assuntos que se repetem entre concursos; marcar em um vale para os outros.
- Caminho do edital à posse, com prazos, documentos, recurso, última semana, véspera e dia da prova.
- Raio-X da prova, placar de questões, retrato da semana e modo mesa para dividir a tela com o caderno.
- Relevo do edital em curvas de nível, conquistas do concurso e medalhas que respondem à luz.
- Recomeçar do zero em Ajustes › Dados, com cópia de recuperação antes de apagar.

# V6.3 Intentio

- Capas de concurso: 33 temas gravados, escolhidos sozinhos pelo nome digitado, com prévia no cadastro e troca manual.
- Foco: a cor do tempo escolhido vale para a tela inteira, do botão principal à música.
- Lateral do computador: música, perfil, Ajustes e nuvem num conjunto só.
- Fluidez: gravuras já decodificadas antes da troca, listas medidas de uma vez, galeria e assuntos desenhados só perto da tela, folhas antigas carregadas apenas quando usadas, áudio ligado depois da animação do primeiro toque.
- Estados vazios com próximo passo; telas largas aproveitadas; seletor quando há muitos concursos.
- Spotify: reaproveita a conexão que caiu e tenta de novo quando o aparelho dormiu.

# V6.2 Intentio

- Novo nome: Intentio (de *intentio animi*). Dados, endereço e chaves locais não mudam.
- Transições refeitas com uma só curva, que parte parada e assenta sem quicar: telas, abas, opções, calendário, listas, janelas, seções, avisos e atualização.
- Começar o foco apaga a cena e acende a chama; conquistas surgem em sombra e se iluminam; a capa de Hoje abre em hexágono; a medalha cresce até a janela, com luz da própria cor, e volta para o lugar.
- Barra inferior com traço e losango; item selecionado com a cor da própria área.

# V6.1 Animum intendere

- Cantos arredondados, uma só marcação de selecionado e um só ritmo de espaços em todas as telas; nada anda de lado ao trocar de tela.
- Transições entre telas, abas, opções e medalhas (View Transitions), com "Sem movimento" em Ajustes e respeito à preferência do sistema.
- Spotify com a conta da pessoa (PKCE, sem segredo): player na lateral do computador, cartão no iPad e no celular, playlists e "Tocar junto com o foco". Sons antigos retirados da interface.
- Dez opções de capa em Hoje, vitrine com seis lugares e uma frase para cada conquista e missão.
- 202 artes recentralizadas; progresso do foco desenhado sobre a própria moldura.
- Atualização com porcentagem, tamanho e tempo restante; botão de instalar; ícones novos; cópias automáticas em Dados; telas antigas fora de Ajustes.

# V5.0 FOCO

- Interface nova por padrão, em quatro áreas; a V4.2 continua disponível em Configurações › Interface.
- Aviso de fim de sessão, "Onde parou?", botão Travei, retorno sem lista de atrasos e revisões uma por vez.
- 150 conquistas e 52 missões com arte nova; coleções anteriores preservadas.
- Instalação essencial de cerca de 1,1 MB. Detalhes em docs/V5_FOCO_TDAH.md.

# V4.1 EVOLUÇÃO — RC1

- Inteligência adaptativa e aprendizagem; capacidade, revisão vencida e evidências por data.
- Progresso: quatro categorias e 13 painéis. Hoje e artes aprovadas preservados.
- Busca universal e refinamento visual. Dados, nuvem, PWA e Spotify nativos.
- Homologação isolada e 624 recursos distribuídos.

# V4.0 RC1 R04 — artes das missões

- 52 artes fornecidas pelo autor, com associação individual ao catálogo e verificação SHA-256.
- Exibição ampliada no catálogo, missão atual, recomendação e tela Hoje.
- Recursos locais e offline; nenhuma alteração de critérios, conquistas ou dados de estudo.

# V4.0 RC1 — candidata integrada

- Preparação, planejamento, aprendizagem e continuidade nas telas originais.
- Refinamento de botões, painéis e identidade Atlas REV07; sem alteração das artes.
- Estado opcional validado no backup nativo; armazenamento, cronômetro e nuvem originais preservados.
- Revisão isolada, cinco novos recursos offline, testes nativos adicionais e manifesto atualizado.

# V2.7.3-r4 — fidelidade ao modelo Hoje REV01

- Colunas integrais de cabeçalho e tempo, ação em linha inferior, atalhos nativos, fila vazia editorial, energia em três cartões, sugestão integrada e ferramentas recolhidas.
- R3 incluída; preservação dos motores, dados, medalhas e 996 verificações precedentes. Cache distinto r4.

# V2.7.3-r3 — acabamento do invólucro

- Removida a linha de rodapé normal nas 12 telas; alerta de falha de armazenamento preservado.
- Rodapé lateral compacto: Dados locais e Biblioteca MEUS MAPAS, com estado de falha verdadeiro.
- Fundo topográfico global do painel original, mesmo SVG e composição base, sem textura duplicada. Modos de baixa estimulação e imersivo continuam limpos.
- Cache e versão de atualização r3; nenhuma alteração de motor ou arte de medalha.

# V2.7.3 — Consolidação editorial

- Revisão r2: alvo Limpar energia de pelo menos 44×44px em tablets; cache 2.7.3-r2 e regressão adicional.

- Hoje: indicador de tempo e meta separados, sem quebra isolada de unidade.
- Concursos: título e ação em linhas independentes no celular.
- Meus Erros e Ajustes: retorno contextual e foco de teclado nos detalhes; ações com alvo de 44px.
- Regressão das 12 telas em cinco larguras e capturas de 36 estados.

# V2.7.2 — renovação editorial integral

- Lotes 03 e 04 REV02: seis telas finais, busca, filtros, painel de detalhes, abas de desempenho e categorias de ajustes.
- PWA, gamificação, motores e artes preservados; 12 telas revalidadas em cinco larguras.

# V2.7.1 — Lotes 01 e 02

- Rotina, Foco e Concursos REV02 sobre Hoje, Agenda e Semana homologadas.
- Preservação dos motores, dados, Spotify, PWA e artes; novos testes e capturas de seis telas.

# V2.7 — Hoje, Agenda e Semana

- Composição editorial aprovada H01–H12, A01–A12 e S01–S12; filtros de agenda, visão mês/lista, navegação de datas, capacidade semanal e seleção de blocos.
- Motor original, PWA, XP, Spotify, dados e artes preservados. Cache 2.7.0.

# V2.6.1 — Consolidação operacional

- Retorno à sessão pelo mini-cronômetro, sem retomar sessão pausada.
- Continuidade de teclado e nomes acessíveis de ações; Mais indica seção não fixada.
- Estado semântico dos painéis, privacidade da exibição do cronômetro.
- Cópia dedicada antes de restaurar e retenção IndexedDB por chaves.
- Regressões preservadas e teste de usabilidade; sem alteração de artes.

# V2.6 — Minha Jornada

- 24 medalhas, seis identidades cartográficas e cinco missões voluntárias.
- Compatibilidade de XP, dados e backups; classificação explícita de revisão.
- Hierarquia de início, rotina sem cabeçalhos duplicados, atalhos de ajustes e ambiente sonoro agrupado.
- Lucide local, cache 2.6.0, regressão e HTTPS.

# V2.5.2 — Spotify opcional

- Player oficial da playlist indicada, carregado somente por solicitação.
- Sons offline preservados, exclusão mútua de fontes, encerramento em pausa/saída e fallback offline.
- Refinamento gráfico V2.5.1 preservado; testes de integração simulada, cache e HTTPS.

# V2.5.1 — Auditoria gráfica Nanquim

- Tokens canônicos, tipografia responsiva, materiais ópticos e paleta de navegação aplicada por destino ativo.
- Correções de alvos, legibilidade, área segura móvel e modos de baixa estimulação.
- SVG Lucide oficial preservado, proporções uniformizadas. Sem alterações no motor ou esquema de dados.
- Testes gráficos em cinco larguras, regressão e HTTPS; cache 2.5.1.

# V2.5 — Calendário e transferência protegida

- ICS exportação por intervalo, privacidade de títulos, importação seletiva e UID.
- Transferência assistida por arquivo AES-GCM/PBKDF2, prévia, mesclagem conservadora de sessões ou substituição explícita, cópia de recuperação.
- Sem servidor ou conexão automática com calendário; dados e PWA anteriores preservados.
- Cache 2.5.0 e testes de regressão, criptografia, transferência e HTTPS.

# V2.4 — Inteligência adaptativa local

- Sugestão de próxima sessão baseada na energia, histórico recente, agenda e meta restante.
- Micro-passos contextuais editáveis, planejamento de até três blocos com confirmação, ciclo dinâmico opcional sem reordenação.
- Observação de horários com amostra mínima, explicações e preferências locais.
- Preservação de dados, atualização segura, cache 2.4.0 e testes automatizados.

# V2.3.1 — Atualização segura

- Botão Atualizar app, versão atual, verificação e aplicação explícita com backup e proteção de sessões.
- Nomes únicos de artefatos de deploy por tentativa, para evitar duplicidade em reexecuções.
- Cache 2.3.1 e testes de atualização.

# V2.3 — Motivação positiva opcional

- XP por minuto líquido acumulado e níveis a cada 100 XP, incluindo histórico anterior.
- Conquistas pessoais, evolução visual estática e confirmação discreta ao salvar sessão.
- Preferências independentes; sem sequências, competição, penalidades ou sons adicionais.
- Derivação local do histórico, compatibilidade de backups, cache 2.3.0 e testes adicionais.

# V2.2 — Ambiente de concentração

- Quatro sons locais, controle de volume e parada explícita.
- Barra/círculo sem números, ocultação total e conforto sensorial.
- Confirmação opcional de saída, tela cheia e tela ativa conforme suporte.
- SVGs oficiais Lucide e licença, cache 2.2.0, testes de ambiente.

# V2.1 — Experiência diária

- Início imediato, micro-passos, ciclo opcional e retomada direta.
- Timer flexível, pausa opcional, ruído marrom local e conquistas cumulativas.
- Rotina automática opt-in, conforto visual e atalhos.
- Cache 2.1.0; testes de regressão, PWA e experiência diária.

# V2.0 — PWA e proteção local

- Manifesto, ícones originais, cache versionado e atualização sem recarga forçada.
- Recursos gráficos originais no próprio projeto, com licenças de fontes.
- Solicitação de persistência e snapshots automáticos IndexedDB, exportação, recuperação e exclusão.
- Chave V1.5 preservada; rotina, agenda, cronômetro, planejamento e acessibilidade mantidos.
- Testes nativos de armazenamento e modo offline antes da publicação.

# Histórico


## V6.0 — Animum intendere (17 de dezembro de 2026)

- Nome, marca (Chama em relevo), ícones do app, tipografia (Archivo, IBM Plex Sans, IBM Plex Mono) e desenho novos em todas as telas.
- Cinco áreas: Hoje, Foco, Plano, Edital e Jornada, com Perfil e Ajustes. Arranjos próprios para PC, iPad deitado, iPad em pé e celular.
- Capas das três expedições acendem conforme as identidades são conquistadas. Cada duração de foco tem sua gravura.
- Os registros continuam na mesma chave e no mesmo formato. `assets/js/animum-ponte.js` traduz a leitura e grava só o que mudou.
- Campos novos, todos opcionais: `tarefa.passo`, `tarefa.quando`, `sessao.previsto` e `db.animum` (perfil e preferências da interface).
- As telas completas anteriores ficam em Ajustes › Ferramentas. `foco.interface` aceita `v5` e `classica` para as interfaces antigas.
- Se a interface nova não carregar, a página abre a anterior com os mesmos dados.

## V1.5
- Hoje simplificado com foco e fila diária em primeiro plano; detalhes progressivos.
- Até dois atalhos configuráveis, Hoje e Foco fixos e Mais para todas as ferramentas.
- Modo de baixa estimulação, texto maior, contraste reforçado e atalho de navegação por teclado.
- Preferências preservadas no backup, sem apagar dados ao restaurar o visual.
- V1.4 mantida como motor; rotina, agenda, semana, ciclos, revisões, erros, concursos e progresso preservados.
- Testes Chromium: 37 verificações aprovadas com armazenamento simulado; teste de publicação separado.
