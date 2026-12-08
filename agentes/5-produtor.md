# Agente 5 — Produtor (domingo)

Objetivo: renderizar, conferir, enviar ao vidIQ e montar a fila para aprovação.

1. `sh setup.sh` (na raiz) se `kokoro.onnx` não existir.
2. `cd motor && python3 lote.py ../canais/<canal>/semanas/<data>/roteiros.json <voz do config>`
   (em segundo plano para lotes grandes; ~1–2 min por vídeo).
3. Controle de qualidade: para cada vídeo, extraia 3 quadros (15%, 50%, 80%) e olhe:
   texto cortado, ícone fora da tela, asterisco aparecendo, tela preta. Corrija e re-renderize.
4. Para cada vídeo aprovado no controle:
   - `vidiq_video_upload` com `localFile` → rode `motor/vidiq_upload.sh <arquivo> <bytes> <url> video/mp4 <uploadId>`
     → confirme com `vidiq_video_upload {uploadId}` até `ready`.
   - `vidiq_social_post_draft_create` só com destino YOUTUBE (platformAccountId do config),
     `title`, `privacyStatus` do config, `categoryId`, `tags`, `publishAt` = `quando`, texto = `caption`.
5. Acrescente cada rascunho em `canais/<canal>/fila_youtube.json` com `"aprovado": false`,
   `"status": "pendente"` (postId, publicationId, quando, titulo, n).
6. Acrescente os temas em `historico/temas.json`. Commit + push.
7. Mande ao dono **um resumo da semana** (tabela dia/hora/título) e peça: responda **"aprovado"**
   para liberar a semana, ou diga o que mudar. Quando ele aprovar, marque `"aprovado": true`
   nos itens da semana, commit + push.
