# Auditoria operacional V2.6.1
Base 804ac620d5cb4aac6287f0245a581efd5ac2afb0. Escopo: 12 telas, navegação, entrada de sessão, concentração, rotina, calendário, semana, concursos, ciclos, revisões, erros, progresso, ajustes, PWA e continuidade. Revisão de código e controles automatizados; não substitui ensaio humano em dispositivo físico.
| Evidência na base | Correção | Controle |
|---|---|---|
| miniTimer era span não acionável | Botão retorna ao Foco sem iniciar/retomar | Sessão ativa e pausada |
| applyVisual retornava antes de ocultar tempo fora do Foco | Suprime números no mini e título | Navegação ativa/pausada |
| render substitui conteúdo e perde foco de teclado | Recupera foco por identidade estável; fallback ao conteúdo | calendário, tarefas, modal |
| Editar/Excluir tarefas sem nome contextual | Rótulos com título escapado | ações de agenda |
| Mais sem indicação em telas não fixadas | aria-current=location e indicação visual | progresso e agenda |
| detalhes de Ajustes fechavam ao renderizar | preservação por chave semântica | transferência |
| painel adaptativo preservava índices em vez de significado | chaves semânticas | regressão de planejamento |
| snapshot lê todos os payloads para retenção | getAllKeys, preserva janela de sete datas | PWA anterior |
| restauração sobrescrevia cópia recente ao salvar | chave dedicada :restore, validação de mudança concorrente | backup anterior recuperável |
| saltos para ajustes podem ficar sob barra fixa | scroll-margin | responsividade |
## Preservação
Não há nova gamificação, mudança de catálogo, imagens, fontes ou dados do usuário; PWA e chave estável. Todos os testes anteriores permanecem; apenas expectativas de versão/cache atualizadas. O teste de publicação compara todos os arquivos do shell.
## Limitações e riscos residuais
Não houve avaliação clínica, teste de leitores de tela físicos, benchmark de desempenho comparativo, auditoria de segurança independente ou inspeção humana de todas as capturas. O ganho de retenção é estrutural (menos leitura de payload), não uma latência medida. A lista de cópias ainda valida os conteúdos completos; consistência multiaba não é transacional global. O Spotify continua dependente do serviço externo e a transferência é manual. Não alterar arte das medalhas.
