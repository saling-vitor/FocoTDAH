# Motor das capas

`assets/js/animum-capas.js` desenha as capas de Hoje em canvas, com as obras do app. É a base para qualquer arte animada nova.

## Como funciona
- Tela lógica: altura 510, largura conforme a tela. `CH` (438) é a linha do horizonte e `BS` (484) o chão das obras. `modo==='c'` é celular ou miniatura (obra no centro).
- Uma cena é uma linha da lista `C`: `[chave, nome, o que se mexe, o que o estudo muda, (g,W,t,p,h,E)=>{…}]`.
  `t` é o tempo em segundos, `p` a parte da meta estudada (0 a 1), `h` a hora e `E` os dados (obra do dia, vizinhas, identidade, órgão).
- `USA` diz quais imagens cada cena carrega. Só a capa em uso baixa as suas.
- `Capas.liga(fn)`, em `animum-fachada.js`, entrega os dados do estudo ao motor.

## Peças prontas
`ceu`, `chao` (paisagem com céu recortado), `estrelas`, `nuvens`, `aves`, `sol`, `lua`, `neve`, `fumaca`, `agua`, `ondas`, `reflexo`, `janela` (acende), `glow` (brilho sem desfoque), `pessoa`, `pier`, `barco`, `lugar` e `poe` (posicionam uma obra).

## Regras
- Traço é o que falta, cor e luz são o que foi feito.
- O movimento fica no lado da obra; o texto segue sobre fundo escuro e quieto.
- Nada de `shadowBlur` ou `filter` por quadro: o brilho vem de um desenho pronto.
- Até 30 quadros por segundo; para com a aba escondida, fora da tela, com janela aberta por cima, em Parado e com "reduzir movimento".
- Não recortar uma figura para mover só um pedaço: se a peça se mexe sozinha, desenhe-a no motor (foi o defeito do Cais).

## Capas do Brasil
Doze cenas ficam em `assets/animum/capas-brasil.js`, fora do pacote essencial: o motor busca o arquivo quando uma delas aparece (`BR`, `traz` e `mais`). As obras novas (MASP, Pampulha, Catedral, MAC) saem de `docs/gerar_brasil.py`.

## Cena nova
1. Escreva a função na lista `C` e as imagens em `USA`.
2. Acrescente a chave em `CAPAS` e `GRUPOS` (`animum.js`) e na lista aceita em `animum-ponte.js`.
3. Paisagem nova: inclua em `docs/gerar_cenarios.py` e rode.
4. `python docs/selar_manifesto.py`, ajuste a contagem nos testes e rode `tests/animum.py`.

## Órgãos em cena
`assets/js/animum-cenas.js` traz os 33 órgãos na lista `O` e o canteiro de peças: `grua`, `andaime`, `carro` (carro, van, ônibus, caminhão, trator), `trem`, `navio`, `aviao`, `bandeira`, `turbina`, `torreE`, `fio`, `pipa`, `carta`, `holofote`, `chafariz`, `arvore`, `trigo`, `curvas`, `giroflex` e `rua`.
- `org:chave` desenha a cena larga; `placa:chave`, a placa na moldura das medalhas.
- O plano de trás só põe no céu o que é do céu (sol, lua, nuvens, estrelas, aves); o resto entra depois da paisagem.

## Cenas das páginas (V10.0)

`assets/animum/paginas.js` desenha o alto de Números, Caminho, Raio-X, Erros, Questões, Em comum, Concursos e Ajustes com as mesmas peças deste motor. Chega sob demanda, fora da instalação essencial.

- A página escreve o estado em `<div class="pc9" data-pg="nome" data-e='{...}'>` (função `cen9`, em `animum.js`). O arquivo lê, cria o canvas e anima a passagem de um estado para o outro.
- Traço é o que falta, cor é o que já foi feito. A tira de botões (`tira9`) fica embaixo da cena, e o toque no prédio vale o mesmo que o toque no botão.
- Nas telas que já tinham uma rua, `casa9` leva o título para o céu dessa cena. Tela nova com cena não precisa de cabeçalho próprio.
- Com o movimento parado, só redesenha quando o estado muda.

### Seis páginas da V10.3
| Página | Cena | Estado `data-e` |
|---|---|---|
| Missões | três lotes na praça, um por esforço | `{sel, l:[{o obra, v 0 a 1}]}` |
| Assuntos | biblioteca, uma estante por matéria | `{m:[{c cor, l:[[id, peso, v]]}], sel, liv}` |
| Revisões | morro em degraus de 1 a 60 dias | `{l:[{id, o, p degrau, v}], sel, d}` |
| Ciclo | roda-gigante, uma cabine por bloco | `{p:[{id, c, v}], at}` |
| Rotina | oficina que abre e fecha | `{m, a, f}` |
| Semana | pátio de cargas, um bloco por sessão | `{d:[[{id, m min, c, f}]], cap, sel}` |

- `MV` guarda o movimento próprio de cada uma (roda que gira, bloco no guindaste, casa que sobe o degrau).
- Assuntos mostra seis estantes por vez (`QT9`). Sem edital, as estantes e as cabines da roda aparecem em traço.
- No degrau cabem três casas lado a lado (duas no celular), sempre com a escolhida entre elas. O resto fica na lista.
- `viv()` dá corpo à cor da matéria na cena; na interface vale a cor original.

## Frente e fundo, e quem entra e sai (V10.1)
- **Quem tem o pé mais embaixo está mais perto e passa na frente.** Toda figura solta (gente, carro, barco, trem, bandeira, árvore) é criada com `figura((g,x,y,…)=>{…})`. Figuras desenhadas em seguida esperam numa fila e saem na ordem do chão; qualquer outro traço solta a fila antes. Se houver figura por último, chame `solta()`.
- **Rua:** gente na calçada (junto dos prédios), veículos no asfalto (na frente). Nas páginas: `PE(i)` e `FX`.
- **Nada some dentro da tela.** Quem cruza a cena inteira usa `passa(W,…)` com folga maior que o próprio tamanho. Quem anda num trecho curto (cais, vão, andaime) usa `volta(t,v,q,L)` e dá meia-volta.
- **Tudo tem dono:** pipa tem criança segurando a linha, fumaça sai de chaminé, andaime encosta em obra.
- **Rua que rola mostra só obras inteiras (V10.2).** `centra()` aumenta a folga entre as obras até a próxima cair fora da borda, e uma seta discreta avisa que a rua continua.

## V10.4: seis cenas novas em `assets/animum/paginas.js`

- `bonde` (Ruas): cada parada é um dia. O bonde para antes das obras do dia, nunca na frente delas. Arrastar a cena (`.arr10`) dispara `CustomEvent('cena',{detail:['ruad',dia]})`.
- `museu` (Conquistas): cinco peças por sala, cada filtro é uma ala. As obras entram em quadros (`quadroO`), as medalhas inteiras (`quadroM`). Traço = falta.
- `metro` (Mapa, V12.2): uma estação para cada linha (bairro de tijolo, cidade de pedra, metrópole de aço). A parede fica em `casca122`, desenhada uma vez; as obras ficam lá fora, atrás do vidro; o trem encosta no ofício atual.
- `festa` (fim da sessão): só quando a obra ficou pronta. A fita é opcional e nada bloqueia as perguntas.
- `postal` (Números): a rua do mês num cartão; `foto(e,w,h)` devolve a imagem para guardar.

Toque sobre a cena: `HIT(E,x,y,w,h,acao,valor,rotulo)` cria botões `.al10` alinhados ao desenho.

## V10.5: travessia, bairros, Rua do ofício, fachada e a avenida refeita

- `travessia` (Campanha): cada ato é um vão com o próprio avanço (`a`), o monumento espera na outra margem (`m`). O ônibus só anda pelos vãos prontos em sequência.
- `bairros` (Cidade): a página manda só o bairro escolhido e os vizinhos. Os arcos acesos são revisões vencidas. Arrastar troca de bairro.
- `oficio` (Perfil): o retrato é da página, por cima; a cena é a rua. A barra do próximo nível continua sendo a grega (`grega8`), nunca uma barra lisa.
- `fachada` (Agenda): a grade de botões (`.fag10`) é HTML e fica por cima do prédio. As medidas de `.fac10` (`--x`, `--w`, `--p`, 78 px no alto, 84 px embaixo) são as mesmas da cena. Mudou um lado, muda o outro.

## V10.6: Minha praça e os selos no Perfil

- `praca` (Perfil): seis conquistas em obra. O terreno (`CTX`: parque, rua, centro, cais) sai de `lugar()` em `animum-fachada.js`, pela maioria do que está exposto; água vale um pouco mais. Lugar vazio é lote tracejado.
- Os selos do ofício (`selo8` com `r`) ficam embaixo da rua e levam até a casa; sem `r`, abrem a medalha (diálogo do perfil).

## V10.7: painel do Hoje e Foco com cena

Cenas novas em `assets/animum/paginas.js`: `dia` (linha do dia), `espera` (ficou de outros dias), `alvo` (próxima prova, o prédio do órgão com a cor do edital visto), `quase` (placas perto de fechar) e `foco10` (Sessão).

`foco10` recebe de `eFoco()` em `animum.js`: `i` tempo escolhido, `f` andamento de 0 a 1, `on` tempo correndo, `z` 0 escolhendo e 1 em sessão, `ps` pausa, `fim` sessão encerrada, `mo` moldura, `os` as cinco obras e `ft` as obras prontas do dia. A rua corre por trás da placa e a placa é a janela da obra. `passa()` atualiza só o tempo e o andamento, sem refazer a tela. Com a opção de obra desligada, vale a tela antiga (`#foco`).

## V10.8: troca de páginas


## V11.0: a mesma régua em todas as páginas

Toda página segue esta ordem: cena com o título, tira de escolhas, **barra de comandos** (`cm11`) e cartões com cena (`c11`). `arruma11()`, em `animum.js`, recebe a página já montada e põe as peças no lugar (`N11`, uma função por página). O concurso se escolhe sempre no alto, à direita (`alto11` e `cur11`).

Cenas novas em `assets/animum/paginas.js`:

| Cena | Onde | Estado `data-e` |
|---|---|---|
| `oficios` | Ofícios | `{o:[obras], p:[0 a 1], n:[nível], sel, k9:[chaves], nm:[nomes]}` |
| `janelas` | Números, doze semanas | `{v:[84 dias, 0 a 1], h: índice de hoje}` |
| `mala` | Caminho, mala da posse | `{v:[0 ou 1 por documento]}` |
| `regua` | Caminho e Números, dois tempos na mesma régua | `{a, b minutos, la, lb rótulos}` |
| `reta` | Caminho, reta final | `{m: 7 semana, 1 véspera, 0 dia}` |
| `premios` | Campanha, as cinco molduras | `{a:[0 a 1], sel, o obra}` |
| `gabarito` | Questões e Raio-X | `{v:[1 acerto, 0 erro], até dez}` |
| `podio` | Concursos, próximos estudos | `{o:[obras], p:[cor], s:[pontos]}` |
| `prancha` | Missões, folha de cada tamanho | `{o:[obras], v:[0 a 1], l rótulo}` |
| `racha` | cada erro anotado | `{o obra, ok, k}` |

As janelas de cadastro usam a mesma cabeça: `cena11()` escolhe a cena pelo título. "Tirar da cabeça", Buscar e Música ficam simples, para abrir rápido. A fonte Anton e a logo antiga saíram da instalação essencial: só a interface clássica usa.

## V12: fundo em planos, tamanho real e o Perfil vivo

- `fundo12(L,W,k,nt,via)` em `assets/animum/paginas.js` pinta uma vez só o fundo de qualquer cena: morros e silhueta, vizinhança com prédios inteiros e o chão de cada trecho. `L` são os trechos `{t,a,b}`, com `t` entre campo, parque, bairro, rua, centro, hist e cais. No encontro de dois trechos entra algo que existe (arvoredo, guia de pedra, escada do cais), nunca um corte.
- `ALT` guarda a altura de cada obra em metros. `alp(h,k)` usa uma escala só até 9 m e comprime daí para cima. `terra12(o)` diz o terreno da obra. Obra nova precisa entrar em `ALT`.
- Cenas na régua nova estão em `NV`. `CF12` diz quais usam o fundo em planos; nelas, `fundo_` e `piso_` substituem `chao` e `chaoR`.
- Postes, fios e árvores são desenhados antes das obras. Na frente delas só passam gente, veículos e o bonde.
- `assets/animum/perfil.js` cuida de Minha praça, Minha cidade e Meus meses. Os selos são pintados a partir das sessões; só a lembrança e o céu ficam guardados, em `perfil.meses`.
- Troca de página (V12.1): `entraTela()` em `animum.js`. A página antiga apaga em 190 ms e a nova acende por partes, só com opacidade. Nada desliza, cresce ou gira: a avenida que havia antes dava tontura e foi retirada.

- Hoje (V12.2): `partida` em `NV`, os cinco tempos com a obra de cada um (`partida9()` em `animum-rumo.js`). O topo ficou só com o assunto, Começar e a barra do dia; recados em `recados9()`.
- V13.0. Marca de seleção: `marca18` (luz baixa no chão); não usar cone nem retângulo de luz. Ruas: `dia18` pinta um dia inteiro no lugar que combina com as obras e a troca funde um dia no outro. Foco: `SK18` e `cid18` mudam céu e cidade conforme a obra. Mapa: cada obra enche a janela dela (`fila122` + `terraco18`). Ajustes: `SEC18` (parede e pranchas) e `BC18` (bancada) dão uma capa a cada seção.
- Retrato: `assets/js/animum-retrato.js` guarda o básico; cortes, óculos, roupas, fundos, letras e o editor ficam em `assets/animum/retrato-mais.js`, que só chega quando é preciso.
- Obras repintadas: `docs/motores/obras_refeitas.py` (87 obras, com a Aleia das Palmeiras nova). Depois de gerar: copiar para `assets/animum/civ/`, `gerar_esbocos.py`, `achar_janelas.py` e `gerar_medalhas.py` com os ids que usam a obra.

## Profundidade (V15.8)
- `Pl18.paisagem(g,W,y,lugar,altura,t,{pl,ho,dx,v0,v1,entre})` desenha a paisagem em planos: cada serra, colina, quadra ou arvoredo é uma folha de `assets/animum/cena/planos-LUGAR.webp`, com cor de ar, foco, névoa e andar próprios. `pl` escolhe os planos (serra só onde o lugar tem serra); `entre(j)` põe algo vivo entre dois planos. Quantas camadas usar depende da cena.
- O sol e o halo são sempre a última camada, com a cor do horizonte.
- `Rim18` faz o fio de luz na borda. A configuração do app está em `window.PRO`.
- Obra não tem sombra: nem no fundo, nem mancha embaixo. O chão nasce na linha do pé da obra (`chao` nas capas, `Y0` nas páginas); piso aparecendo por trás dela faz a obra flutuar.
- Efeito em cima da obra: `luzes` usa as janelas reais (`docs/achar_janelas.py`); `soNaObra` recorta brilho e reflexo na silhueta. Obra redesenhada pede conferir as posições dos efeitos da capa dela.
- Rua: quem vai na via de lá fica inteiro acima da faixa. Movimento no fundo só quando o lugar pede.
- `assets/js/animum-fundo.js` é o fundo da página: Horizonte em camadas ou uma folha só que desliza com a rolagem.

## V16: Traço da obra em tudo o que vive
- Linguagem: `docs/TRACO_DA_OBRA.md`. Todo o desenho de gente, frota, árvores e bichos mora em `assets/js/animum-gente.js` (`VIDA`). `pessoa`, `carro`, `busto17`, `obreiro`, `bici`, `arvore` e o `peca` das cenas só chamam esse arquivo.
- Régua única: 48 unidades = 1,70 m. Criança 1,15 m, carro 1,50 m, kombi 2 m, ônibus 3,10 m, porta 2,10 m.
- Frota: cinco corpos (carro, kombi, ônibus, caminhão, moto). Serviço usa o mesmo corpo com `VIDA.corpo` e a carga ou o símbolo por cima.
- Parado ou sentado, o rosto nunca vira. Só quem anda balança a cabeça, de leve.
- Gente dentro das obras: `docs/motores/viva.py PASTA [ids]` desenha a obra com e sem gente e grava `civ/`, `vivo/ID.webp` (fundo e frente) e `vivas.json`, que vira `assets/animum/vivas.js`. No app, `drawImage` troca sozinho a imagem da obra pela folha viva. Só `<img>` continua com a gente pintada.
- Obra pequena entra na régua em `docs/motores/n05r.py`: `com(id, m=unidades por metro, t={ordem:(x, pé, ação, lado)})`. Vitrine guarda respiro da porta sozinha (`vit`). Nada de piso em perspectiva.
- Depois de gerar: copiar, `gerar_esbocos.py`, `achar_janelas.py` (repor a linha `AnimumBases`), atualizar `HU18` e selar.

## V16, segunda parte: recorte, rua, medidas do corpo e datas

**Recorte da obra** (`Rim18`, `SOM18` em `animum-capas.js`): quatro sombras na silhueta, na ordem fio quente (0 -2 2), halo quente (0 -3 10), sombra média (0 10 14) e sombra longa (0 24 34). Vale o mesmo que quatro `drop-shadow`, feito uma vez por obra. A sombra cai sobre a cidade e acaba na linha do chão. Céu com brilho .88 e saturação .85 (`atras18`); névoa fina entre a cidade e a obra.

**Rua** (`Rua18(g,W,y,cal,yb)`): longe claro e fino, perto escuro e grosso, juntas abrindo do meio para as bordas, faixa de pedestre que cresce e calçada de cá fechando a frente. `Rua18.trilha` é o caminho onde não passa carro, e vai até a mesma borda: trocar de bairro não mexe na altura do chão. Nunca desenhe asfalto à mão numa cena.

**Troca de lugar** (`ASS18`, `ORD18` em `paginas.js`): diga o que conta como lugar novo na cena e ela entra andando, com borda macia.

**Medidas do corpo** (28 unidades = 1 m): pessoa 1,70; assento 45 cm; mesa 75 cm; 62 cm de largura por pessoa; passo 75 cm, ligeiro 87,5 cm. A perna e a roda giram pelo caminho andado (`PASSO`, `andou` em `animum-gente.js`), nunca pelo tempo.

**De frente ou de lado:** banco, balcão, barraca, vitrine e janela pedem a figura de frente (`fr:1`, `deFrente`; nas pinturas, `gen_fr` em `kit2.py`). À mesa, um de frente para o outro, de lado para quem vê (`mesa`, `joga`). `viva.py` descobre sozinho quem está atrás de um balcão e guarda em `frente.json`.

**Datas e obras do ano** (`animum-cidade.js`: `DT`, `ano18`): tudo sai das sessões guardadas. A obra da data ocupa o tempo dela no Foco até ser erguida uma vez no período. De 2027 em diante, a obra do mês só entra no Foco depois de pronta; mês perdido vira 8 horas de foco, uma missão por vez.

**Cronômetro:** `P.continuar` devolve a sessão ao relógio com o mesmo id; `P.corta` tira o tempo sem ninguém. `T.base` marca onde a obra ficou pronta, e o que passa disso inaugura (`INAU`, `inau18`).

## V17: chão com ponto de fuga, rua que corre e obra vazia no Foco

- **Chão.** Todo piso passa por `Rua18.terreno(g,a,b,y,h,tipo,W)` ou, guardado em folha, por `Rua18.piso(g,W,y,h,tipo,cores)`. Tipos: `pedra`, `laje`, `bloco`, `grama`, `trigo`, `tabua`, `saibro`, `terra`. As linhas que vêm abrem a partir do meio da cena e as fiadas se afastam. Nunca desenhar chão com linhas verticais paralelas.
- **Contato.** Quem anda tem sombra em dois tempos (`pisa`, em `animum-gente.js`): miolo escuro no pé e sombra larga para o lado oposto à luz.
- **Rua que corre com o dedo.** `window.MUNDO18` é quanto o mundo andou. Pessoas, veículos, bichos, juntas da calçada, faixas e travessias descontam esse valor (`passa`, `chao17`, `marcas`). O pano de fundo anda com `window.ANDA18`; o horizonte vai mais devagar. A câmera é `cam18`, com deslize e resistência nas pontas.
- **Água.** Só em cena de água. Obra de beira d'água na rua ganha uma doca (`MAR18`, `doca18`). O Foco de cais tem píer, água e deque.
- **Construção.** Cena com `sem:1` liga `VIDA.vazio`: a obra aparece sem a gente pintada. Traço e gravura já saem sem gente de `docs/gerar_esbocos.py`.
- **Sem limite.** Sexta parada do Foco: chave `sl`, moldura `moldura-sl.webp` (`docs/motores/moldura_sl.py`) e obra própria (`obraFoco('sl')`).
- **Árvore.** O modelo sai só da ordem dela na cena, nunca do tamanho: arrastar ou trocar de página não troca a árvore.

## V18: medalhas em objetos e Minha vitrine

- As 162 medalhas (96 do Concurso, 66 do Vida) deixaram de ter obra. Cada família é um tema, e o objeto cresce com a meta. Identidades, especializações, especiais e missões continuam sendo obras.
- **Objeto:** cor fosca por peça, uma sombra em faixa do lado de baixo à direita, fio de luz só no alto e contorno `#26160c`. Nada solto: peça sem apoio encosta no móvel, no chão, no galho ou na borda.
- **Chão:** sempre com ponto de fuga (`cenas_medalhas.py`: horizonte em y 430, fundo do chão em y 700, objeto em y 748). Fundo em dois planos, longe e perto, com véu de ar. Sem pessoa nenhuma, nem ao longe.
- **Camadas** em `assets/atlas-camadas/{concurso,vida}`: `cF` céu, `fF` longe, `lF` perto e chão, `o-N` objeto, `bF-T` moldura, `kF-T` medalhão, `p-N` placa. A imagem inteira é a soma delas, com `c` a 1,06, `f` a 1,045 e `l` a 1,03 a partir de 50% e 73%; a animação começa nesse ponto, por isso a troca não dá salto.
- **Movimento** (`viva18` em `animum.js`): só na conquistada, aberta. Para ao virar, com movimento reduzido ou com a opção Parado.
- **Minha vitrine** (`praca17` em `paginas.js`): seis nichos iluminados, cada medalha de pé no pedestal, tábuas em profundidade e nada na frente.
