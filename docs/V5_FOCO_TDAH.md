# V5.0 FOCO

Interface padrão a partir desta versão. A V4.2 continua no app: Configurações › Interface › "Usar interface anterior". A troca vale só para o aparelho (`localStorage['foco.interface']='classica'`) e não altera dados.

## O que mudou

- **Fim da sessão:** aviso parado com Mais 5 min, Pausar e Concluí; som suave e vibração configuráveis. Ao concluir: "Terminou?" e "Onde parou?", que vira a próxima ação.
- **Hoje:** uma próxima ação, até três tarefas e "Ver o resto". Atrasadas ficam em "Ficou de outros dias", com Distribuir na semana, Guardar e desfazer.
- **Travei:** três saídas curtas para quando não dá para começar.
- **Revisões:** uma por vez, em 1, 7, 15, 30 e 60 dias. Avança quando lembra, encurta quando esquece, com limite diário.
- **Navegação:** Hoje, Foco, Plano e Edital. As outras telas viraram abas dentro dessas áreas.
- **Captura rápida:** Anotar em qualquer tela; a triagem fica em Hoje.
- **Progresso:** Previsto e realizado compara o tempo estimado com o registrado.
- **Arte:** 150 conquistas e 52 missões redesenhadas em `assets/atlas-v5`, com miniaturas em `mini/`. As coleções anteriores permanecem no repositório e no Estúdio.
- **Instalação:** o essencial caiu de cerca de 62 MB para cerca de 1,1 MB. As artes são guardadas conforme o uso, em cache próprio.

## Código

`assets/js/foco-v5.js` é carregado por último e reorganiza as telas já prontas; `assets/css/foco-v5.css` é restrito a `body.v5`. Campos novos e opcionais em `db`: `task.parou`, `task.guardada`, `task.anterior`, `task.esqueci`, `topic.parou`, `session.tarefa` e `foco5.revisoesDia`. A chave de armazenamento é a mesma.

## Testes

- `python tests/foco_v5.py` cobre a interface padrão.
- Os testes herdados rodam na interface anterior com `PYTHONPATH=tests/classica`.
- Depois de mudar qualquer arquivo publicado, rode `python docs/selar_manifesto.py` e troque a versão do cache em `sw.js`.

## Limites conhecidos

- As camadas antigas de CSS e JS não foram unificadas; a V5 entra por cima delas.
- O iPhone não oferece vibração a páginas web, e o aviso com a tela bloqueada depende do sistema.
