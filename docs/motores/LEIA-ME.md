# Motores gráficos do Intentio

Tudo o que o app desenha sai daqui. Com estes arquivos dá para criar obra, medalha, capa, órgão e fundo novos no mesmo traço.

| Para criar | Arquivo | Como |
| --- | --- | --- |
| **Obra** (casa, praça, monumento) | `docs/motores/motor_obras.py` | Escreva a função com as peças `o.r`, `o.p`, `o.arco`, `o.e`, `o.l` e chame `grava(...)`. 100 exemplos prontos em `obras_mundo.py`, `obras_brasil.py` e `obras_brasil2.py`. |
| **Esboço e traço** da obra | `docs/gerar_esbocos.py ID` | Sai do próprio desenho. |
| **Medalha** (as 162, em objetos) | `docs/gerar_medalhas_conceito.py concurso 8` | Objeto em `docs/motores/medalhas/`, fundo e chão por família em `docs/motores/cenas_medalhas.py`. Grava a imagem, o traço, a miniatura e as camadas do movimento. |
| **Identidade, especialização, missão e moldura** | `docs/gerar_medalhas.py ID` | Cena Horizonte, friso grego e romano, frontão e arco. `placas` refaz as do Foco. |
| **Capa animada** | `assets/js/animum-capas.js` | Uma função por cena. Guia em `docs/MOTOR_DAS_CAPAS.md`. |
| **Órgão em cena** | `assets/js/animum-cenas.js` | Uma linha na lista `O`, com grua, trem, navio, veículos e bandeiras prontos. |
| **Paisagem** | `docs/gerar_cenarios.py` | Cidade, parque, campo, serra, patrimônio, água e mata, nas cinco cores, e os planos do fundo de cada lugar (`planos-NOME.webp`). |
| **Fundo do app** | `docs/gerar_fundos.py` | Prancheta, Horizonte e Planta. |

## Obra nova, passo a passo
1. `cd docs/motores` e escreva a função (veja o começo de `motor_obras.py`).
2. `python minha_obra.py` grava em `saida/`. Copie os arquivos para `assets/animum/civ/`.
3. `python docs/gerar_esbocos.py ID`.
4. Em `assets/js/animum-civitas.js`, registre `["ID","Nome",largura,altura]` em `MUNDO` e o período, o lugar, a data, o ano e o estado em `HIST`.
5. `python docs/selar_manifesto.py`, ajuste a contagem nos testes e rode `tests/animum.py`.

## Regras do traço
- Contorno marrom escuro, luz de cima à esquerda, textura leve e chão claro.
- Obra de autor com direito vigente não é redesenhada; use obra em domínio público, engenharia ou criação própria.
- Traço é o que falta; cor é o que foi feito.
- Obra não tem laje: a base da imagem é o chão. `kit2.faz` e `nant.faz` cortam a calçada; `AnimumBases` fica vazio (não rodar `docs/achar_bases.py`). Obras em cima da água mantêm a água.

Precisa de Python 3 com Pillow, numpy e opencv; os geradores de medalha e fundo usam também playwright e Chrome.
