# Agente 1 — Analista (domingo)

Objetivo: dizer o que funcionou na semana que terminou e o que mudar, com números reais.

1. Para cada canal em `canais/`, leia `config.json` e `historico/temas.json`.
2. Busque as métricas dos Shorts publicados nos últimos 7 dias:
   - Preferência: Windsor (`get_connectors` → `get_fields` connector `youtube` → `get_data`).
     Campos úteis: views, likes, comments, shares, average view duration / percentage,
     subscribers gained, por vídeo.
   - Alternativa: vidIQ (`vidiq_user_videos`, `vidiq_video_stats`) se houver créditos
     (`vidiq_balance` primeiro; cada consulta custa 5).
   - Sem nenhuma fonte disponível: escreva isso no relatório e siga com os aprendizados
     anteriores. **Nunca invente número.**
3. Escreva `canais/<canal>/semanas/<data-do-domingo>/relatorio.md` com:
   - tabela por vídeo (título, views, retenção média, inscritos ganhos);
   - top 3 e piores 3, com hipótese do porquê (tema, gancho, duração, horário);
   - 3 a 5 decisões para a próxima semana (o que repetir, o que cortar, o que testar).
4. Atualize `config.json` → `aprendizados` com as decisões que se confirmaram.
5. Commit + push.
