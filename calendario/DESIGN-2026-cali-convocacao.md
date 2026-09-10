# DESIGN — Cali 2026 (sistemas novos)

Figma MCP **não está nesta sessão**. Direção gerada no **Maestro** (`gpt-image-2`, kie, US$ 0,05 × 4). As artes de IA ficam em `saidas/2026-cali-convocacao/direcao-maestro/` — o modelo inventou cadeira de rodas; **não publicar**.

Peças publicáveis: foto real do Yuri + os quatro sistemas gráficos, em `scripts/cali_layouts.py`. **Não** usar `python3 -m yuri.build --pecas posters` neste slug: o toolkit antigo sobrescreve.

| # | Designer | Arquivo | O que mudou vs. o toolkit |
|---|---|---|---|
| 1 | Swiss / trilho ouro à esquerda | `01_rumo_a_cali_4x5` + `9x16` | **RUMO A CALI** no lugar de CONVOCADO. Sem cabeçalho duplicado. |
| 2 | Brutalista, tipo no topo, bloco ouro | `02_regua_4x5` + `9x16` | Frase no alto, não na base. |
| 3 | Número herói, centro, sem pílula | `03_400m_4x5` + `9x16` | Só o 1:02.83. |
| 4 | Cinemático, sem chrome | `04_proxima_9x16` | Story: PRÓXIMA / PARADA / CALI. |

Cali: 100m e 400m T72. Sem arremesso.

## Revisão de 10/09/2026 — peças regeradas

As sete peças de 07/09 tinham dois defeitos que só aparecem medindo o arquivo:
a tipografia estourava a largura do quadro (`A RÉGUA MUDOU DE TAMANHO` e
`1:02.83` saíam cortados nas laterais) e o rodapé caía dentro dos 300px que a
UI do Story cobre no 9:16. Os arquivos em disco também não eram reproduzíveis
por `scripts/cali_layouts.py` — quem regerasse pelo script obtinha outra peça.

O script passou a ajustar o corpo da fonte até a linha caber na caixa útil
(`ajusta()`) e a ancorar o rodapé acima da faixa reservada. Os véus foram
aliviados para a foto voltar a aparecer. As versões antigas ficaram em
`saidas/2026-cali-convocacao/posters/_superado-20260907/`.

Antes de publicar qualquer pacote:

```bash
python3 scripts/verifica_pecas.py saidas/<slug>/posters
```

O verificador reprova texto encostado na borda e, no 9:16, qualquer elemento
dentro dos 300px inferiores. Os pacotes de 07/08 e 13/08 já passam.
