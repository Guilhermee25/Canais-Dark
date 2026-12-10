# Agente 6 — Publicador (todo dia, 6h de Brasília)

Objetivo: enviar ao YouTube até 3 Shorts aprovados por dia (limite do vidIQ grátis).

Para cada canal em `canais/`:
1. Leia `fila_youtube.json`. Pegue os 3 primeiros itens com `aprovado: true` e `status: "pendente"`.
   Itens com `aprovado: false` NUNCA são enviados.
2. Para cada item:
   - Se `quando` ainda está no futuro: `vidiq_social_post_draft_update` com destino YOUTUBE,
     `publishAt` = `quando` (edições antigas podem ter apagado o horário).
   - Se `quando` já passou: `vidiq_social_post_draft_update` com destino YOUTUBE,
     `publishAt: null` e `privacyStatus` do config (publica na hora).
   - `vidiq_social_post_publish` com `postId`, a `revision` retornada e `publicationIds: [publicationId]`.
   - `vidiq_social_post_status` para pegar a URL. Marque `status: "enviado"`, `url`, `enviado_em`.
   - Se der erro de limite diário, pare e deixe o resto para amanhã. Outro erro: `status: "erro"` + motivo.
3. Commit + push da fila.
4. Avise o dono em uma ou duas linhas: o que foi enviado (links) e quantos aprovados restam.
   Se a fila de aprovados acabou, avise que falta aprovar a próxima semana.

## Nota (10/12)
Agendar Instagram/TikTok de um rascunho apaga o `publishAt` do YouTube e muda a `revision`.
Antes de enviar: `vidiq_social_post_draft_get` → se o YouTube estiver sem horário, reaplique
`publishAt` (do campo `quando`) e `privacyStatus: public` com `draft_update`, e publique só o
`publicationId` do YouTube com a revision nova.
