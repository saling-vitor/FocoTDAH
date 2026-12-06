# Auditoria gráfica — FOCO V2.5.1
Base FOCO 1db47214d3b5a981d4e05c4e10885bc1bcbfd78c; referência painelestudos 158c274f5d4a4d08506b4b36834c6ec340819847 (somente leitura).
## Escopo e critérios
Revisão dos nove CSS do FOCO, interface.js e HTML; comparação com os cinco arquivos nanquim-* (tokens, tipografia, materiais, aplicação, study) e regras relevantes das camadas 2/4/5, mobile-first, study-dashboard e study-planner. Testes originais nanquim-design-system e solid-iconography usados como referência. Não se transportam regras de capas, PDFs, leitor ou biblioteca. Não é uma auditoria clínica nem inspeção física em iOS.
| Divergência | Refinamento |
|---|---|
| Paleta duplicada sem vínculo semântico | Tokens canônicos copiados; aliases no adaptador |
| Escala de 14 tokens não adotada integralmente | Escala original, tipografia local; Anton e Mono 500 não utilizados, omitidos da declaração |
| 10–11px em rótulos comuns | Tabbar 12px e legendas sem reduzir para microtexto |
| Vidro barra sempre scrolled e modal opaco | Material barra 22px, painel/modal 28px, sem blur aninhado; fallback |
| Ícones SVG Lucide 19px/1.7px | Geometria 20px/2px; fonte oficial SVG mantida em vez das máscaras PNG do portal, sem alterar ícones |
| Navegação sempre em latão | Pigmentos originais somente no destino ativo; latão único em baixa estimulação; correspondências FOCO documentadas no CSS |
| Espaçamento acumulado de módulos | Cartões 16px/12px, raios 14px, ritmo 14px/12px; hierarquia compacta, sem novos controles |
| Botões de ações 36px e update duplicado entre 761–900px | Alvos 44px e botão móvel apenas quando menu lateral não aparece |
| Quiet/daily/env não uniformemente ocultavam textura/vidro | Todas preferências relevantes vencem cascata; fallback contraste e reduced transparency |
| Sem área segura de iOS explícita | viewport-fit e env(safe-area-inset-*) |
| Anel legado residual em timer visual alternativo | Ocultação do pseudo-elemento residual |
## Preservação
Nenhum módulo de domínio alterado: somente identificação de versão em app.js e pwa.js, HTML de folhas de estilo/viewport, cache, documentação e testes. Chave de armazenamento, funcionalidades, formas de navegação e atualização mantidas. Nenhuma alteração no painelestudos.
## Verificações
Testes de estilo computado, fontes, vidro, contraste e preferências, telas em 1440/1024/820/390/320px, modais, alvos e modo imersivo. Os testes do navegador são verificações automatizadas, não uma revisão humana de cada captura nem validação de dispositivo físico.
