# Revisão — Grana 8-Bit, semana 2026-12-10

Fonte da checagem: `fatos.md` (mesma pasta). Todas as mudanças foram feitas direto em `roteiros.json`; os campos e o formato continuam os mesmos.

## Mudanças por vídeo
- **01 leite no fundo:** a s2 apresenta o "atravessar a loja" como "uma explicação *comum*" (não como fato provado). A s5 traz a logística (câmara fria perto do estoque) como "o outro motivo". As duas legendas foram ajustadas e indicam a logística como provável motivo principal.
- **03 carrinho grande:** a s2 cita "pesquisas ligam carrinho maior a mais compras". A s4 não afirma mais que "o cérebro" quer preencher o espaço: agora é "muita gente sente vontade". Legendas ajustadas.
- **04 altura dos olhos:** novo título, **"Por que as marcas disputam a altura dos olhos? #Shorts"**; o anterior ("produtos caros ficam na altura dos olhos") não tinha base. A s1 acompanha o título. A s3 era um gráfico `bars` com números inventados (45/100/35) e virou `icon` (moeda, "ESPAÇO NOBRE"), dizendo que pagar por destaque é "prática comum". A s2 diz "costuma olhar primeiro". Legendas ajustadas.
- **06 compra triste:** a s2 diz "pode dar" uma sensação de recompensa. Legendas ajustadas.
- **07 música lenta:** o fato foi confirmado. A legenda passou a citar o periódico (Journal of Marketing).
- **16 produtos mudam:** a s5 diz "a ideia é quebrar esse hábito" e a s6 diz "menos chance de gastar". A legenda diz "estratégia comum no varejo".
- **17 últimas unidades:** na s4, "avaliados como melhores" virou "mais desejáveis", que é o que o estudo mediu. Na s6, "quase sempre" virou "muitas vezes". A legenda cita "Worchel e colegas, 1975".
- **19 casa de apostas:** novo título, **"Por que a casa de apostas ganha no longo prazo? #Shorts"**; "sempre ganha" era literalmente falso para uma aposta isolada. A s1 acompanha o título. Na s4, "No longo prazo" virou "Aposta após aposta", para não repetir. A legenda ganhou "Conteúdo educativo, sem incentivo a apostas. Proibido para menores de 18 anos."
- **20 cheiro das lojas:** a s3 diz "pode fazer você ficar mais tempo". Legendas ajustadas.
- **21 preço por quilo:** a legenda cita a Portaria MJSP 392/2021 (aviso no rótulo por pelo menos 6 meses).

Nenhum número falado mudou, então não foi preciso refazer contas nas legendas. `caption` e `caption_tiktok` receberam as mesmas edições.

## Itens conferidos e aprovados sem mudança
- **Retenção:** em todos os 21 vídeos, a s1 é a pergunta do título, a resposta chega na s2 ou s3, e a fala tem entre 69 e 82 palavras.
- **Regras:** nenhuma recomendação de investimento. O 05 (cheque especial) fala só de reduzir o limite e trocar a dívida, o que é educação sobre dívida. Os vídeos com conta ilustrativa (05, 08, 10, 12, 13, 21) já tinham "simulados" ou "simulação" na legenda.
- **Formato:** JSON válido; tipos e ícones existem em `motor/templates.py`; cada `[etiqueta]` tem uma palavra; nenhum `%` nos `cap`; `list` com no máximo 18 caracteres; a última cena é `cta`; títulos com no máximo 70 caracteres + #Shorts.
- **Mesmice:** nenhuma sequência de tipos de cena se repete na semana (o 04 mudou de sequência e continua único). Nenhum tema repete o histórico (`temas.json`, semana 2026-12-01).

## Atenção para a próxima semana
- 17 dos 21 títulos começam com "Por que…". Não reprovei nenhum, mas vale variar o formato dos ganchos na próxima pauta (política contra conteúdo repetitivo).
- 01 e 10 têm sequências de cena parecidas (big-char-icon-brain-…), mas não iguais.
