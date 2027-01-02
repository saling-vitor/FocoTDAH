---
name: intentio
description: Regras visuais e técnicas do app Intentio (FocoTDAH). Use SEMPRE, antes de qualquer outra skill, ao criar, mudar, revisar ou animar qualquer parte do app - telas, capas, cenas, obras, pessoas, veículos, chão, medalhas, missões, mapa, cores, vidro, botões, transições, textos ou marca - e ao testar ou preparar uma versão. Tem prioridade sobre impeccable, improve-animations, choreograph, mobile-native e webapp-testing.
---

# Intentio

App de estudo e de vida com obras de arquitetura desenhadas. HTML, CSS e JavaScript puros, com canvas; sem React e sem etapa de build. Dois modos: Concurso (`index.html`) e Vida (`vida.html`).

## Quem manda

1. O pedido atual do dono do app.
2. Esta skill e `decisoes.md`, ao lado.
3. Os guias em `docs/`.
4. As outras skills, só no que não contrariar os itens acima.

Se duas regras baterem, vale a mais nova. Se outra skill sugerir mudar algo já decidido, não aplique: registre a sugestão e pergunte. Mudança visual grande começa por conceitos para ele escolher.

## O que ler antes

| Vai mexer em | Leia |
|---|---|
| Aparência de qualquer tela | `decisoes.md` |
| Gente, veículo, bicho, mobiliário | `docs/TRACO_DA_OBRA.md` |
| Capa, cena de página, rua, chão, fundo | `docs/MOTOR_DAS_CAPAS.md` (as seções do fim são as mais novas) |
| Obra, medalha, paisagem | `docs/motores/LEIA-ME.md` e `docs/MOTORES_GRAFICOS.md` |
| Marca | `docs/MARCA.md` |
| Algo que existe nos dois modos | `docs/DOIS_MODOS.md` |

## Regras que nunca se quebram

**Escala**
- Uma régua só em toda cena e em toda camada: 48 unidades = pessoa de 1,70 m (28 por metro). Criança 1,15 m, carro 1,50 m, kombi 2 m, porta 2,10 m, ônibus 3,10 m.
- Ônibus nunca é menor que as pessoas. A gente pintada na obra, a do fundo e a da frente combinam entre si.
- Se a pessoa não cabe na escala certa, ela sai dali. Não se encolhe gente.
- As obras guardam o tamanho real umas em relação às outras (`ALT`, em `assets/animum/paginas.js`).

**Chão e apoio**
- Nada voa. Pé, roda e base encostam no chão; ponte chega às margens; pipa tem quem a segure.
- Todo terreno, piso, calçada ou plano tem profundidade e ponto de fuga, nunca chapado de frente. Use `Rua18.terreno`, `Rua18.piso` e `Rua18`; não desenhe asfalto ou piso à mão.
- `docs/MOTOR_DAS_CAPAS.md` ainda diz, na V16, "Nada de piso em perspectiva" para obra pequena. Essa linha foi superada: vale a perspectiva.
- Nenhuma obra tem o retângulo de chão (laje) embaixo, nem mancha de sombra. O chão nasce na linha do pé da obra.

**Gente e veículos**
- Tudo sai de `assets/js/animum-gente.js` (`VIDA`). Não crie boneco nem carro novo fora dele.
- Dentro de qualquer veículo, a pessoa aparece só do peito para cima, com a cabeça inteira na janela.
- Frota padronizada: mesmos corpos e mesma roda em todas as cenas.
- Em banco visto de frente, barraca, loja e balcão, a pessoa fica de frente. À mesa, uma de frente para a outra.
- Perna e roda giram pela distância andada, não pelo tempo.

**Desenho**
- Contorno `#26160c`, cor fosca, sombra em faixa, luz de cima à esquerda. Sem degradê, metal ou brilho de plástico.
- Traço é o que falta; cor é o que já foi feito.
- Capas usam sempre as obras refeitas.
- Poste, fio e árvore ficam atrás da obra. Na frente só passam gente e veículos.

**Interface**
- Fundo preto e discreto: o foco é a informação. Vidro em tudo que se sobrepõe, sempre com fundo que garanta a leitura.
- Cores apagadas, nada vivo ou neon.
- Pense cada tela em computador, iPad e celular. Toque mínimo de 44 px.
- Fluidez vem primeiro. Troca de página é "Acender": só opacidade, nada desliza, cresce ou gira.
- Respeite "Sem movimento", o ajuste do aparelho e Vivo, Calmo ou Parado.

## Como usar as outras skills aqui

- **impeccable**: use `audit`, `critique`, `polish`, `adapt`, `optimize` e `clarify`. Trate tudo como refinamento, nunca como redesenho. Não use `bolder`, `overdrive`, `colorize`, `new-work` ou `craft` sem pedido expresso. Vidro, fundo escuro e paleta são decisões, não defeitos. Não instale o gancho automático sem perguntar.
- **improve-animations**: para travamento, quadros perdidos e movimento que pula. A vida das cenas é pedida; não a retire por ser "animação demais". Corrija o custo.
- **choreograph**: para a ordem em que as partes de uma tela acendem. Não traz de volta deslizar entre páginas.
- **mobile-native**: para toque, teclado, áreas seguras e altura no iPad e no celular. Confira o que já existe antes de acrescentar. Diga o que só o aparelho real confirma.
- **webapp-testing**: para abrir, clicar e fotografar. Veja abaixo.

## Desempenho das cenas

- Até 30 quadros por segundo. Nada de `shadowBlur` ou `filter` por quadro.
- Só se mexe o que está à vista; para com a aba escondida ou com janela aberta por cima.
- Arquivos pesados chegam sob demanda, fora da instalação essencial.

## Ver antes de entregar

Sirva a raiz e fotografe as telas mudadas:

```
python .claude/skills/webapp-testing/scripts/with_server.py \
  --server "exec python -m http.server 8765 >/dev/null 2>&1" --port 8765 -- python seu_teste.py
```

O `exec` e o `>/dev/null 2>&1` são necessários: sem eles o servidor trava no meio do teste ou fica aberto depois.

Use 1440 x 900, 1024 x 1366 (iPad em pé) e 390 x 844. Espere um elemento da tela, e não `networkidle`. Olhe as imagens, não só o resultado do teste. Depois confira:

- [ ] Pessoa, porta, carro e ônibus na mesma régua
- [ ] Tudo apoiado; nenhuma laje; chão com ponto de fuga
- [ ] Nada importante cortado, coberto ou atrás de poste
- [ ] Texto legível sobre o vidro nos três tamanhos
- [ ] Cena viva quando parada, e quieta com "Sem movimento"
- [ ] Concurso e Vida iguais no que é comum

## Preparar uma versão

1. Se a mudança vale para os dois modos e existe em `assets/vida`, mude nos dois lugares.
2. Mudou um recurso da instalação: troque a versão do cache em `sw.js`.
3. Atualize `CHANGELOG.md` em português simples.
4. `python docs/selar_manifesto.py` e acerte as contagens nos testes.
5. `node --check` nos arquivos mudados, `python tests/animum.py`, `python tests/modos.py` e os testes da área.
6. O envio ao `main` publica o site. Só envie quando ele tiver pedido para publicar.
