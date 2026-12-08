# Canais Dark

Esteira de agentes (Claude) que produz e publica YouTube Shorts para canais sem rosto.

- `CLAUDE.md` — regras e mapa da esteira (lido por todo agente)
- `agentes/` — o roteiro de cada agente: Analista, Pesquisador, Roteirista, Revisor, Produtor, Publicador
- `canais/<canal>/` — configuração, fila de publicação, histórico de temas e uma pasta por semana
- `motor/` — gerador de vídeo em pixel art (voz Kokoro pt-BR, legenda animada, trilha 8-bit)

## Ciclo
- **Domingo:** Analista → Pesquisador → Roteirista → Revisor → Produtor. Termina pedindo ao dono "aprovado".
- **Todo dia 6h:** Publicador envia 3 Shorts aprovados ao YouTube (limite do vidIQ grátis).

## Novo canal
Copie `canais/grana8bit/` para `canais/<novo>/`, edite `config.json` (nicho, voz, handle,
platformAccountId do canal no vidIQ), zere `fila_youtube.json` e `historico/temas.json`.
