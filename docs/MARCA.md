# Marca do Intentio

**Do traço à cor.** O hexágono alto e a chama continuam os mesmos. À esquerda está o traço, à direita a pintura fosca: o traço falta, a cor já foi feita. É a regra de todas as obras do app.

| Peça | Onde usar | Arquivo |
|---|---|---|
| Chama | Só onde a marca fica pequena: topo, menu, carteira, avisos, meta do dia, aba do navegador | `assets/brand/intentio-chama.svg` |
| Marca inteira | Todo o resto: ícone do app, abertura, atualização, Ajustes, prancha de compartilhar | `assets/brand/intentio.svg` |
| Só no traço | Conteúdo por fazer, fundos | `assets/brand/intentio-traco.svg` |
| Uma cor | Papel, carimbo, fotocópia | `assets/brand/intentio-uma-cor.svg` |
| Selo | Aviso do sistema (Android pede uma forma branca) | `assets/brand/intentio-selo.png` |
| Compartilhar | Prévia do link | `assets/brand/intentio-compartilhar.png` |

No código, tudo sai de `assets/js/animum-marca.js` (`desenho`, `sinal`, `enche`, `viva`, `traco`, `umaCor`). `enche(q,id)` enche a chama com o andamento de 0 a 1; `viva(q,id)` faz o mesmo com a marca inteira.

- A chama sozinha (`sinal`) é a versão reduzida: vale até uns 60 px de largura. Acima disso, sempre a marca inteira.
- Cores: latão `#D4AD70`, brasa `#C4643F`, mel `#D99A56`, marfim `#F3E4C2`, tinta `#161F26`, preto `#0E0C0A`, céu `#241534` a `#A8604E`.
- Cores de estado da chama: brasa no dia a dia, ardósia (`#6F9AB8`) no Foco, sálvia (`#86A884`) quando a meta foi concluída.
- Letras: Archivo 600 no nome; IBM Plex Sans espaçada em "Focu" e nos textos.
- Sem brilho de metal, sem girar, sem inverter os lados e sem mudar a proporção 64 × 96.

Para refazer os arquivos depois de mudar o desenho: `python docs/gerar_marca.py`.
