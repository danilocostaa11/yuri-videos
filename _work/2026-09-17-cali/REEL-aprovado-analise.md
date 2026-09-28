# Reel aprovado (feito no CLI) — engenharia reversa

Arquivo: `video_add3c29e0959.mp4` (cache Hermes, 2026-09-28).
Análise: ffprobe + scene detection + diff de frames + OCR (rapidocr) — vision indisponível no momento.

## Specs do arquivo recebido
- 352×640 (9:16), 30fps, 9.9s, h264, ~730 kbps — versão comprimida (provável preview/re-encode do Telegram; original deve ser 1080×1920)
- **Sem faixa de áudio** no arquivo recebido (só stream de vídeo)

## Estrutura narrativa (o pulo do gato: contraste DIA × NOITE)

| Tempo | Cartela (fixa abaixo do header) | Imagem | Técnica |
|---|---|---|---|
| 0–2.9s | **DE DIA: RISADA NA PISTA** | Yuri no treino, climão de leveza | montage de cortes rápidos (corte a cada ~0.3s) |
| 3.0–3.9s | **A NOITE: BLOCO DE SAÍDA** | largada, tensão | contagem animada **5–4–3–2–1** no meio da tela |
| 4.0–4.4s | **LARGOU!** | saída | pico de movimento (maior diff do vídeo) |
| 4.5–6.1s | **FRAME VERDE / NA FRENTE** | Yuri à frente na corrida | plano mais longo, sem cortes |
| 6.25–7.4s | **14.79 / OURO** | chegada | **freeze frame** + número estourando |
| 7.5–8.4s | **1º LUGAR / CALI · COLOMBIA** | freeze | freeze frame + resultado |
| 8.5–9.9s | **O BRASIL NO TOPO / @yuri_caball** | end card | CTA final (handle) |

## Elementos de layout persistentes
- **Header fixo no topo** o vídeo inteiro (estilo transmissão esportiva):
  `CALI · COLOMBIA` / `FRAME RUNNING T72` (topo ~57–75px em 640)
- As cartelas de narrativa ficam logo abaixo do header (~113/148px): duas linhas,
  rótulo curto em maiúsculas + frase.
- Conteúdo ocupa o resto da tela 9:16.

## Técnicas identificadas (perfil de movimento confirma)
1. **Montagem de cortes rápicos** nos primeiros 3s (~10 cortes, 0.2–0.6s cada)
2. **Virada de clímax no 3.0s**: troca "DE DIA → A NOITE" muda o tom inteiro
3. **Contagem animada 5-4-3-2-1** na largada (sincronizada ao bloco)
4. **Pico de ação em "LARGOU!"** (diff de frame 54.5 — o maior)
5. **Freeze frames nos resultados** (movimento ~0 de 6.5–8.5s): o número fala
6. **End card curto** (1.4s) só com frase + @handle
7. Duração total curta (9.9s) — sobra zero gordura

## Por que aprovou
- Conta uma história com contraste (diversão de dia / foco à noite) em <10s
- Nada de texto decorativo: cada cartela é um beat da narrativa
- Resultado (14.79 / OURO / 1º LUGAR) em freeze = momento de absorção
- CTA final discreto com @yuri_caball

## Replicável no nosso pipeline
- Nosso v6 (18.5s) é o mesmo princípio (capa → largada → chegada → freeze CTA),
  mas mais longo e sem o contraste dia/noite nem a contagem animada.
- Próximo reel: aplicar (a) header fixo estilo transmissão, (b) contagem animada
  na largada, (c) 2 blocos de clima oposto, (d) freeze nos números, (e) ≤10s.
