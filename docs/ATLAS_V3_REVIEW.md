# Atlas V3 — candidata isolada

Base oficial: `42eef7b49919286feaa5c47d51fe17c476e0d220`.
Ramo: `atlas-v3-review`. Não publicar nem mesclar sem homologação.

- Catálogo original FocoJourney preservado (24/6/6 e cinco missões legadas).
- Expansão opt-in: 96 medalhas, 18 identidades, 24 especializações, 12 especiais e 52 missões; uma missão ativa por vez.
- XP exclusivamente pelo tempo líquido já registrado pelo motor original. Sem XP por cadastrar ou cumprir missões.
- Campanhas e expedições vinculadas por IDs, não nomes.
- Estado opcional `atlasV3` no backup já existente; validação estrita do campo; histórico observado após ativação.
- Nuvem mantém o protocolo original de snapshots; precisa de teste de regressão e homologação com ambiente controlado. Não usar conta real nos testes.
- Os seis critérios de especializações originais seguem o aplicativo publicado, não os critérios experimentais divergentes do HTML.
- Pausas: o registro nativo não possui ID de sessão associado. A métrica usa pareamento conservador de pausas concluídas e sessões no mesmo dia. Não afirma causalidade.
- Artes originais em produção intactas; novos emblemas provisórios em SVG, não artes definitivas. Os 24 SVG individuais aprovados foram importados sem redesenho, com SHA-256 de referência em tests/atlas.py. Os 12 WebP de produção permanecem intactos.
- A interface não cria sessões fictícias. Ações reais usam os módulos nativos.
- O cache candidato contém os novos arquivos; o rótulo público de versão é mantido até homologação.
- Workflow exclusivo de revisão: sem permissão de Pages, sem publicação, sem uso de credenciais reais.

- Revisão de fidelidade: paletas e glifos provisórios restaurados segundo o HTML aprovado; objetivo, energia, histórico das missões, série e apresentação em grade/lista adicionados. A Bússola considera o concurso selecionado, assuntos menos estudados e pendências. Testes de nuvem mockados cobrem o estado Atlas.

- SHA-256 do conjunto JSON dos 114 SVG provisórios extraídos do HTML aprovado: `719a4ec4d4c6e0bec58a47771de24b8215e279df1e4d722dd4801a8fc2969611`. O teste coteja os SVG gerados na candidata. A missão de quinze minutos em três dias considera minutos pós-aceite inclusive em data já estudada antes do aceite.

- Pré-publicação: lista real do verificador de distribuição contém 95 arquivos (83 iniciais + 6 identidades + 6 especializações). Corrigidas as asserções antigas 55/61/67. O workflow Pages executa os testes específicos do Atlas antes do deploy; a revisão isolada ensaia o verificador em HTTP loopback sem publicar. A verificação HTTPS real continua exclusivamente pós-deploy.
