# Agente 3 — Roteirista (domingo)

Objetivo: transformar a pauta em roteiros prontos para o motor, com título, descrição e tags.

Saída: `canais/<canal>/semanas/<data>/roteiros.json` — lista no formato do motor:

    [{"slug": "01_amigo_secreto", "title": "Título do Short #Shorts",
      "caption": "descrição do YouTube: gancho + 2-4 linhas úteis + pergunta + 'segue o @...' + 5 hashtags",
      "tags": ["..."], "quando": "2026-12-14T07:30:00-03:00",
      "scenes": [ {"id":"s1","type":"char","p":{...},"cap":"..."}, ..., {"id":"cta","type":"cta","p":{},"cap":"..."} ]}]

Estrutura que funciona (ver aprendizados): gancho com número/dor na cena 1 → nome do problema
→ mecanismo → dado real → solução prática → CTA. 6 a 8 cenas, 20–30 s. Dica antes dos 10 s.

Texto `cap` (legenda na tela = fala): `*palavra*` destaque amarelo (pode várias palavras);
`[palavra]` etiqueta roxa (uma palavra, normalmente a última). Números por extenso quando a voz
fala; use `"say"` se a fala for diferente da legenda. Sem `%` na legenda. Última cena: id `cta`.

Tipos de cena (`p.bg` em todas: green, orange, blue, purple, pink, gray, red, gold, night, sky, teal):
- `char`: g m/f, mood n/happy/sad, pose normal/up/shrug/point/wave/think, props [ícones], q, pill
- `icon`: icon, s (1-4), n, pill, pc [r,g,b]
- `big`: text, sub, color
- `count`: from, to, prefix ("R$ "), suffix, label, color
- `bars`: items [[rótulo, valor, [r,g,b], "texto"], ...] (2-4)
- `vs`: left/right {icon,label}, win
- `list`: items [[ícone, "ATÉ 18 LETRAS"], ...] (2-4)
- `stack`: label · `no`: icon, pill · `brain`: pill · `cta`

Ícones: coin, bill, wallet, card, phone, food, piggy, crown, brain, bag, gift, cart, tag, house,
car, calendar, clock, target, fire, chartup, chartdown, lock, warning, candy, tree, coffee, bank,
snowball, bulb, check, x, dice, people, heart, arrow, arrowdown, bolt.

Exemplo completo: `canais/grana8bit/semanas/2026-12-01/roteiros.json`.
Varie tipos de cena e cores entre vídeos da mesma semana. Commit + push.
