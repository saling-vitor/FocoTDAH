# Atlas — preparação de artes definitivas (sem publicação)

Base: 097066458f4f2b0757cc56ed329d5617f6f02ea7 (descende da candidata homologada ac45995530d2a8c4dfe71dced1231d6e0ce7ca64). Ramo exclusivo atlas-art-review. Nenhum merge, nenhuma implantação.

- 72 medalhas, 12 identidades, 18 especializações, 12 especiais. 114 IDs novos; 36 itens originais intocáveis.
- Registro FINAL_ART inicialmente vazio; vetores originais de referência mantidos e exportáveis. Só uma arte explicitamente aprovada por ID e SHA-256 substitui a representação visual. Não altera XP, metas, conquistas, dados, chaves ou sincronização.
- Receber PNG RGBA separado, ideal 4096 px nativos quando possível. Mínimo de admissão 1024 no maior lado e 600 no menor (não é equivalência a 4K). Revisão humana de moldura, cores chapadas, símbolos, transparência e sem metalização antes de aprovar. Não redimensionar o PNG mestre para simular 4K.
- Preservar mestres PNG fora do repositório; derivada WebP lossless até 1024 px, sem recorte, sem alterar proporções, com canal alfa.
- Nomes esperados e IDs em docs/atlas_art_catalog.json. Instalar Pillow e executar: python tools/atlas_art_intake.py --input /pasta/png --approvals /pasta/approvals.json --output /pasta/nova-saida
- approvals.json usa { "medal-25": { "approved": true, "sha256": "<hash do PNG aprovado>" } }. Nunca marcar automaticamente.
- O script apenas gera derivados + registry.json + integration.json em nova pasta fora do repositório. Para integrar depois de autorização: copiar os WebP aprovados ao ramo, substituir FINAL_ART pelo JSON de registro em uma linha e FINAL_ART_FILES pela lista gerada em uma linha, atualizar identificador de cache e as respectivas expectativas de teste, executar tests/atlas_art_registry.py, regressão completa, teste de distribuição e offline. Não alterar o motor de dados ou o catálogo. Nenhum asset definitivo é integrado neste preparo.
- O workflow separado testa o ramo sem permissão de Pages. Os 95 hashes existentes mais um por arte efetivamente integrada são obrigatórios; no lote integral serão 209.
- O verificador técnico não comprova fidelidade artística ou distinção semântica. Aprovação visual individual permanece necessária.
