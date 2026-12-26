# Marca do Intentio

**Do traço à cor.** O hexágono alto e a chama continuam os mesmos. À esquerda está o traço, à direita a pintura fosca: o traço falta, a cor já foi feita. É a regra de todas as obras do app.

| Peça | Onde usar | Arquivo |
|---|---|---|
| Marca inteira | Abertura, ícone, prancha de compartilhar | `assets/brand/intentio.svg` |
| Só no traço | Conteúdo por fazer, fundos | `assets/brand/intentio-traco.svg` |
| Uma cor | Papel, carimbo, fotocópia | `assets/brand/intentio-uma-cor.svg` |
| Selo | Aviso do sistema (Android pede uma forma branca) | `assets/brand/intentio-selo.png` |
| Compartilhar | Prévia do link | `assets/brand/intentio-compartilhar.png` |

No código, tudo sai de `assets/js/animum-marca.js` (`desenho`, `medio`, `sinal`, `viva`, `traco`, `umaCor`). `viva(q,id)` enche a marca com o andamento de 0 a 1.

- Abaixo de 32 px, use só a chama (`sinal`). Entre 20 e 40 px de largura, use `medio`.
- Cores: latão `#D4AD70`, brasa `#C4643F`, mel `#D99A56`, marfim `#F3E4C2`, tinta `#161F26`, preto `#0E0C0A`, céu `#241534` a `#A8604E`.
- Cores de estado da chama: brasa no dia a dia, ardósia (`#4B6D88` e `#8FABC4`) no Foco, sálvia (`#5F7F64` e `#9DB58F`) quando a meta foi concluída.
- Letras: Archivo 600 no nome; IBM Plex Sans espaçada em "Focu" e nos textos.
- Sem brilho de metal, sem girar, sem inverter os lados e sem mudar a proporção 64 × 96.

Para refazer os arquivos depois de mudar o desenho: `python docs/gerar_marca.py`.
