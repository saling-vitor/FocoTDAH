# Motores gráficos do Intentio

Tudo o que se mexe ou é pintado no app sai destes arquivos. Nenhum depende de serviço de fora.

| O que faz | Arquivo | Como criar mais |
|---|---|---|
| Obras pintadas (478) | `docs/motores/*.py` | Escreva a obra em `obras_brasil2.py` e rode o motor. Guia em `docs/motores/LEIA-ME.md` |
| Esboço, traço e dobro de definição | `docs/gerar_esbocos.py ids` | Rode depois de criar ou mudar uma obra |
| Topos cortados | `docs/completar_topos.py` | Acrescente a obra em `ALVO` com `ponta`, `reto`, `copa` ou `mastro` |
| Janelas que acendem | `docs/achar_janelas.py` | Rode depois de criar obras. Gera `assets/js/animum-janelas.js` |
| Medalhas e folhas de missão | `docs/gerar_medalhas.py ids` | A obra e o texto de cada uma ficam em `assets/js/animum-pecas.js` |
| Paisagens de fundo das cenas | `docs/gerar_cenas_capa.py` | |
| Capas animadas | `assets/js/animum-capas.js` | Guia em `docs/MOTOR_DAS_CAPAS.md` |
| Órgãos, identidades e capas das telas | `assets/js/animum-cenas.js` | Uma linha em `O` (órgão), `EXTRA` (identidade) ou `TELAS` |
| Vida nas ruas e canteiro do Foco | `assets/js/animum-vida.js` | Ver abaixo |
| Player de música | `assets/js/animum-player.js` | Um jeito novo entra em `MOD` |
| Fotos de perfil e carteira | `assets/js/animum-retrato.js` | Um ofício novo entra em `OF` (obra, paisagem, céu, chapéu) e em `RO` (roupa) |

## Regras que valem para todos

1. Traço é o que falta, cor é o que foi feito.
2. Toda obra pisa num chão. Ponte usa `margens()`, que leva o tabuleiro até a terra firme e põe cidade nos dois lados.
3. Gente e trabalhador têm a mesma altura: `pessoa` em escala 1 equivale a `obreiro` em escala .84.
4. Só se mexe o que está à vista. Enquanto a tela troca, os motores calam (`window.AnimumCala`).
5. Tudo respeita "Sem movimento", o ajuste do aparelho e o "Movimento da capa" (vivo, calmo, parado).

## Vida nas ruas

Qualquer cena ganha vida com dois panos: `<span class="vd8 atras" data-fixo></span>` atrás das obras (céu, aves, pontes) e `<span class="vd8 afrente" data-fixo></span>` na frente (janelas, gente, veículos, barcos). Numa cena pequena, um só: `vd8 u`. O lugar vem da classe `c-cidade`, `c-parque`, `c-agua`, `c-campo`, `c-serra` ou `c-patrimonio`.

## Canteiro do Foco

`EQ` diz quantos trabalhadores cada porte recebe e `CHEGA`, em que parte da sessão cada um entra. `tipoObra` escolhe o ofício pelo nome da obra. Os ofícios e as cores ficam em `COR`; as ferramentas, em `obreiro`.
