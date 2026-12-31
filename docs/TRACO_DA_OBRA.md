# Traço da obra: a linguagem e como ela é feita

## A ideia
Gente, veículos, barcos, bichos e mobiliário são desenhados como as obras do app. Quem olha a cena vê um desenho só. Antes havia contorno preto na gente, verde-escuro nos carros e marrom nos prédios, e as pessoas andavam de frente, duras, todas com o mesmo corpo (`imagens/0-como-era-antes.png`).

Cinco regras fazem a linguagem:
1. **Um contorno só**, o marrom das obras.
2. **Cor fosca**, com uma sombra em faixa. Nada de degradê nem brilho de plástico.
3. **Luz de cima, à esquerda**, em tudo, mesmo quando a figura vira para o outro lado.
4. **Uma régua só** para pessoa, porta, carro e ônibus.
5. **Tudo tem peso**: pé no chão, joelho que dobra, mão que segura a coisa.

## Cores
| Uso | Valor |
|---|---|
| Contorno | `#26160c` |
| Sombra em faixa | `rgba(34,14,16,.2)` por cima da cor |
| Fio de luz no alto da peça | `rgba(255,246,222,.34)`, só em peça com mais de 20 unidades de largura |
| Roupas e veículos | `#c8533f` `#3f7f94` `#d99a3e` `#5f8a54` `#8a5f94` `#c96f86` `#e6d3a8` `#4a628a` |
| Calças | `#3b4a63` `#5b483c` `#46503e` `#6a5570` `#2f3440` |
| Pele | `#e8b88c` `#b0713f` `#f1cca6` `#7d4a2c` `#cb9163` `#5a3622` |
| Cabelo | `#2b1a12` `#5b3520` `#191210` `#b9b4ac` `#a86c34` `#7c3218`; idoso `#cfcac2` |
| Vidro aceso, creme, pneu, calota | `#f8dc9c`, `#fff0d0`, `#2c2226`, `#d8c8a8` |

## Traço
- Pessoa: contorno de 1,5 no corpo, 1,4 na cabeça e 1,1 no sapato. Veículo: 1,9 a 2,2.
- Braço e perna são linhas grossas: primeiro a linha do contorno (largura + 2,7), depois a cor por cima. Pontas e juntas redondas.
- O braço e a perna de trás são a mesma cor 24% mais escura. É isso que separa os dois sem outro traço.
- Sombra da pessoa: faixa vertical nos 38% do lado oposto à luz. Sombra do veículo: faixa horizontal nos 34% de baixo.

## Régua
48 unidades = pessoa de 1,70 m, ou 28 unidades por metro.

| Peça | Largura x altura |
|---|---|
| Carro | 108 x 42 |
| Kombi | 120 x 55 |
| Ônibus | 253 x 87 |
| Caminhão | 200 x 84 |
| Criança | 0,64 do adulto |
| Roda do carro, da kombi, do caminhão e do ônibus | raio 9, 9,5, 12 e 13 |

Na obra, a pessoa tem a altura da gente que estava pintada, medida pela porta.

## A pessoa
De três quartos, olhando para onde anda. Cabeça grande (raio 6,1) encostada nos ombros, **sem pescoço comprido**. Perna de 20,5, do quadril ao tornozelo, em duas partes iguais. Tronco com 10,4 de largura, que varia de 0,92 a 1,12. Rosto simples: dois olhos perto da frente, nariz no contorno, sorriso curto, uma orelha e um toque de cor na bochecha. Pisca de vez em quando.

Um número por pessoa (a semente) decide pele, cabelo, penteado, roupa, chapéu, óculos, barba e idade. Mesma semente, mesma pessoa, em qualquer quadro.

**Ordem de pintura:** braço de trás, objeto de trás, perna de trás, mochila, perna da frente, tronco, cachecol, cabeça (cabelo de trás, rosto, cabelo, chapéu), objeto do meio, braço da frente, objeto da frente.

### O passo
Para cada perna, com a fase `F` (a outra perna usa `F + π`):
```
coxa   = sen(F) * 0,5 + 0,05
joelho = 0,10 + 0,95 * max(0, cos(F)) ^ 1,3
canela = coxa - joelho
```
- Calcule os dois tornozelos e **suba ou desça o quadril até o mais baixo tocar o chão**. O pé nunca flutua, e o corpo ganha o balanço certo.
- A fase avança com a distância andada, não com o tempo: cerca de 0,156 por unidade. Se a pessoa para, a perna para. O pé não desliza.
- Correndo: 0,86 no lugar de 0,5, joelho até 1,5, corpo inclinado e cotovelo fechado.
- Parada: pernas quase juntas, respiração leve no ombro, e às vezes vira a cabeça.

### As mãos mandam
Quando a pessoa segura algo, defina o ponto da mão e ache o cotovelo pela conta de dois segmentos (função `dobra`). Vale para guidão, violino, xícara, carrinho e guarda-corpo. O mesmo serve para pés em pedal. Assim a mão está sempre onde deveria.

### Atos
Cada pessoa faz uma coisa. Há 30 atos prontos em `codigo/gente.js` (veja a prancha 4). O lugar escolhe: praça tem pipoca e criança com balão; estação tem mala; noite tem guarda-chuva; obra tem capacete.

## Veículos
- Perfil limpo e volume cheio, com poucas linhas: porta, friso, para-choque creme.
- Roda igual em toda a frota: pneu escuro, calota creme e cinco furos.
- Farol pequeno, com brilho curto.
- Dentro, só do peito para cima, e a cabeça inteira cabe na janela.
- Ambulância, bombeiro, betoneira, trem, bonde e barcos usam o mesmo contorno, a mesma cor fosca e a mesma roda (prancha 3).

## Gente viva na obra
As pessoas eram parte da pintura, por isso pareciam chapas. A obra passa a ter três camadas:
1. **Fundo:** a obra sem ninguém.
2. **Gente:** desenhada ao vivo, no piso certo, cada uma com o seu ato.
3. **Frente:** o que passa na frente delas (guarda-corpo, coluna, balcão, poste).

Como foi feito: todas as pessoas pintadas passam por uma função só, `gen_`, em `docs/motores/kit2.py`. O script `codigo/obras_vivas.py` troca essa função. Na primeira passada ela só anota o lugar, e sai o fundo. Na segunda, ela apaga a folha quando a primeira pessoa seria pintada, e o que vem depois é a frente. O script fica em `docs/motores/` para rodar. Com `--lista`, mostra as 474 obras que têm gente pintada.

Cada pessoa é uma linha: `[ato, x, y do piso, altura, lado, cor, semente]`, em partes da obra. O script sugere o lugar. **O ato e o ajuste fino são escolha de quem olha a obra.**

## Erros que já apareceram
- Faroleiro fora da galeria, flutuando.
- Músico escondido atrás da coluna.
- Cabeça cortada em passarela baixa. Se a pessoa não cabe na escala certa, ela não fica ali; não se encolhe gente.
- Pessoa atrás do poste ou do canto da casa.
- Pessoa sentada em banco alto, com os pés no ar.
- Cabeça de motorista cortada pelo teto do carro, e chapéu cortado no carro aberto.
- Reflexo de vidro em diagonal que, junto do caixilho, parece um "4".
- Árvore nova menor que a antiga, que esvaziou a tela Ruas.
- Trem quase da altura das pessoas.

## Para conferir cada peça
- [ ] Contorno marrom, cor fosca e luz da esquerda
- [ ] Na régua, ao lado de uma pessoa e de uma porta
- [ ] Pé, roda ou base encostados no chão
- [ ] Nada importante escondido ou cortado
- [ ] Legível no tamanho real, em computador, tablet e celular
- [ ] Tem vida quando parada
