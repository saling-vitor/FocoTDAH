# Auditoria transversal das 12 telas

Base 822d217 (708 verificações). Correções comprovadas nas capturas 820/390: tempo/meta de Hoje e título de Concursos; medição de quatro botões de Meus Erros a 42px (alvo de conforto do projeto: 44px). Auditoria de código: seleção em Meus Erros e Ajustes rolava sem transferir foco ao detalhe; retorno exigia rolagem. Novos atalhos contextuais somente no celular. Não alteram registros nem motores.

Revisão: Hoje — ação primária, fila, meta; Agenda — filtros, calendário e teclado; Semana — seleção e capacidade; Rotina — rituais/energia; Foco — cronômetro/áudio; Concursos — título/cobertura; Ciclos — ordem e próximo bloco; Revisões — quatro situações; Meus Erros — detalhes e alvos; Progresso — abas e XP; Ajustes — rascunhos/categorias; Mais — busca/destinos. Preservar os contratos aprovados, os tokens, ícones e artes. Não adicionar funções sem evidência de necessidade.

Teste adicional: 12 telas × cinco larguras, título visível, percursos de uma ação, foco e retorno, persistência, contraste, offline e JS. Medição diagnóstica de mediana de cinco renderizações síncronas com layout; não é Core Web Vitals, nem latência em aparelho físico. O desempenho deve ser interpretado como indicativo de cenário sintético. Não equivale a teste com leitor de tela ou pessoas com TDAH.

## Revisão corretiva r2

Alvo Limpar energia: de 38px para pelo menos 44×44px em tablets de 701–1024px. Desktop e celular mantêm as regras aprovadas. Revalidação de cinco larguras, teclado, preservação de tarefas/sessões/meta e persistência offline; teste HTTPS adicional no iPad simulado. Cache de shell distinto 2.7.3-r2, versão de produto 2.7.3 mantida. As duas tentativas do workflow original passaram em 852 verificações e falharam exclusivamente na implantação Pages. Nenhuma alteração de motor, arte ou dados.
