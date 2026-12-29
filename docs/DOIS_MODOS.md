# Concurso e Vida

Um site, dois modos, uma conta.

- `index.html` é o Concurso e usa `assets/js`, `assets/animum` e `assets/atlas-obra`.
- `vida.html` é o Vida: os mesmos arquivos, menos os que são só dele, em `assets/vida` (telas, catálogo de medalhas e missões, nuvem) e `assets/atlas-vida` (artes).
- `assets/js/intentio-modo.js` vem antes de tudo: define o modo, separa a memória, desenha o seletor e faz a troca.

## O que é separado
Tudo o que o Vida grava no aparelho leva o prefixo `vida:` (memória, cópias de segurança e trava da sessão). O Concurso continua com as chaves de sempre. Só o login da conta fica no mesmo lugar.
Uma cópia de segurança de um modo não abre no outro (`db.animum.modo`).

## Nuvem do Vida
Usa a tabela `foco_vida_revisions`. Para criar, rodar `docs/nuvem-do-vida.sql` uma vez no SQL Editor do Supabase. Sem ela, o Vida guarda tudo no aparelho.

## Quando mudar algo
O que vale para os dois modos e está em `assets/vida` precisa ser mudado nos dois lugares. `python tests/modos.py` confere a separação.
Artes do Vida: `python docs/gerar_medalhas_vida.py`.
