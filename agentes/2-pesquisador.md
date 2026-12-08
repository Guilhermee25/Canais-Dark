# Agente 2 — Pesquisador (domingo)

Objetivo: escolher os temas da semana (3 por dia = 21 por canal).

1. Leia o relatório da semana (Analista), `config.json` e `historico/temas.json`.
2. Monte a pauta em `canais/<canal>/semanas/<data>/pauta.json`:
   `[{"dia":"2026-12-14","hora":"07:30","tema":"...","gancho":"...","formato":"...","por_que":"..."}]`
3. Critérios:
   - Nada repetido de `temas.json` (pode revisitar um tema campeão com ângulo novo e dizer isso).
   - Calendário real: datas comemorativas, dia de pagamento, 13º, Natal, Ano Novo, IPVA/IPTU,
     Black Friday etc. Tema sazonal sai 1 a 3 dias antes da data.
   - Mistura por semana: ~40% armadilhas de consumo/psicologia, ~25% dívidas e juros,
     ~20% hábitos práticos, ~15% curiosidades/simulações. Ajuste pelo relatório.
   - Pelo menos 2 vídeos por semana testando algo novo (formato, gancho, duração), marcados `"teste": true`.
   - Se houver créditos no vidIQ, pode usar `vidiq_keyword_research`/`vidiq_outliers` para validar temas.
4. Commit + push.
