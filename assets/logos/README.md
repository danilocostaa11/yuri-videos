# Logos de patrocinador

PNG com **fundo transparente**. O toolkit redimensiona por altura, preservando
a proporção — não precisa vir no tamanho certo.

Uso na ficha do evento:

```json
"patrocinadores": [
  {"logo": "assets/logos/clinica.png", "altura": 52, "inverter": true}
]
```

- `altura` em px na escala 1× (o reel renderiza a 1.5× sozinho). Padrão: 52.
- `inverter: true` descarta a cor e pinta a silhueta de **branco**, usando só o
  alpha. É o padrão, e é o que salva logo escura sobre peça escura — que é o
  caso da maioria das peças aqui. Use `false` só para logo já claro ou quando a
  cor da marca for inegociável (aí confira o contraste na peça gerada).

A faixa fica **acima** do rodapé e, no 9:16, sempre acima dos 300px do
`SAFE_BOT`. O `base_bloco()` já reserva o espaço — o texto não desce por cima.
