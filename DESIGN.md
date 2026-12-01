# DESIGN.md — Housen Co.

Regras de design do site da Housen Co. (café, vinho e coworking em Jaguariúna). Cada regra veio de um pedido ou de uma aprovação do dono do projeto. Antes de mudar a interface, leia este arquivo. Depois de mudar o CSS, rode `python3 scripts/check-design.py`.

Público: clientes que encontram a casa no Google, a maioria pelo celular. Sensação: elegante e premium.

## Cor e texto

- **A paleta, a marca e os textos só mudam quando o dono pedir.** As cores vivem como tokens no `:root` de `index.html` (`--espresso`, `--roast`, `--cream`, `--crema`, `--caramel` e os derivados, como `--paper`, `--caramel-deep` e `--whatsapp`). As fontes são Archivo (títulos) e DM Sans (texto). Nunca escreva uma cor direto numa regra: use ou crie um token no `:root`.
  Why: o trabalho pedido é de acabamento e movimento; cor, marca e texto são decisões do dono.
  <!-- 2026-12-01: "Não mude cores, marca nem textos sem eu pedir: o foco é acabamento e movimento." Checagem: scripts/check-design.py -->

## Movimento

- **Nada de colagem com parallax, faixa de texto correndo, ou abas e carrosséis que avançam sozinhos. Movimento só aparece como resposta a uma ação do visitante (tocar, clicar, abrir).**
  Why: o dono rejeitou a versão com esses efeitos por estar poluída; ele quer o site "menos poluído, mais minimalista e moderno".
  <!-- 2026-11-30: "Consegue deixar igual ao primeiro, menos poluido, mais minimalista e moderno" / "seria somente igual ao segundo, mas adicionar algumas imagens somentes" -->

- **Exceção: o selo redondo do topo ("COFFEE • WINE • WORK • JAGUARIÚNA"), girando devagar, é marca e fica.** Não remova numa limpeza de movimento. Ele para com movimento reduzido.
  Why: o dono escolheu de volta a versão que tem o selo. *Inferido; o dono deixou a decisão comigo ("faça como achar melhor").*
  <!-- 2026-12-01: escolha da versão 2 com o selo; confirmação delegada: "faça como achar melhor" -->

- **Hover só existe dentro de `@media (hover:hover) and (pointer:fine)` e só muda cor ou opacidade, em até 150ms. Hover nunca move, aumenta ou levanta nada.**
  Why: no celular o hover "gruda" depois do toque; e efeito que move em algo visto toda hora deixa o site lento. Aprovado no diagnóstico com as skills do Emil Kowalski.
  <!-- 2026-12-01: "Corrija tudo" (lista de diagnóstico aprovada). Checagem: scripts/check-design.py -->

- **Todo elemento clicável reage ao toque com `:active { transform: scale(.97) }` em `160ms var(--ease-out)`. Cartões grandes usam `.98`; ícones e botões redondos, `.95`.**
  Why: o toque precisa de resposta imediata para o site parecer instalado, não "um site no navegador". Aprovado no diagnóstico.
  <!-- 2026-12-01: "Corrija tudo" -->

- **Toda transição usa `var(--ease-out)` (`cubic-bezier(0.23, 1, 0.32, 1)`) ou `ease` para troca de cor. Nunca `ease-in`, nunca `transition: all`, nunca `scale(0)`. Duração de interface até 300ms (menu 200ms ao abrir e 150ms ao fechar; galeria ampliada 250ms e 200ms).**
  Why: curvas padrão do navegador são fracas e `ease-in` atrasa o momento que o visitante está olhando. Aprovado no diagnóstico.
  <!-- 2026-12-01: "Corrija tudo". Checagem: scripts/check-design.py -->

- **Ação de teclado não anima: setas e Esc trocam ou fecham na hora.**
  Why: quem usa teclado repete a ação muitas vezes; animação ali parece atraso. Aprovado no diagnóstico.
  <!-- 2026-12-01: "Corrija tudo" -->

- **Com `prefers-reduced-motion: reduce`, todo deslocamento some e a opacidade fica. O selo para de girar.**
  Why: o dono pediu para respeitar quem prefere menos animação.
  <!-- 2026-12-01: "Respeite quem prefere menos animação (prefers-reduced-motion)." -->

## Interação

- **Uma lista de opções de espaço ou de plano mostra a foto e a legenda da opção escolhida ao ser clicada (como as opções de coworking ao lado da foto).**
  Why: nas palavras do dono, a página deve fazer "a pessoa ficar com vontade de conhecer o local"; ver o espaço de cada opção faz isso.
  <!-- 2026-11-30: "essa parte, faça interativa, ao clicar na opção mostra a imagem e a legenda referente" -->
