# Canais Dark — esteira de canais sem rosto

Este repositório é a memória e o motor de uma rede de agentes que produz e publica
YouTube Shorts para canais "dark" (sem rosto). Tudo que um agente aprende ou decide
fica salvo aqui: sessões de nuvem são temporárias, o repositório não.

## Regras que valem para todos os agentes
1. **Leia antes de agir:** `canais/<canal>/config.json`, o relatório mais recente em
   `canais/<canal>/semanas/` e `canais/<canal>/historico/temas.json`.
2. **Publicação só com aprovação do dono.** O dono aprova o lote da semana com uma
   mensagem ("aprovado"). Um lote aprovado fica marcado `"aprovado": true` na fila.
   O Publicador só envia itens aprovados. Nunca publique nada que não esteja aprovado.
3. **Nada inventado.** Métricas vêm das ferramentas (Windsor/vidIQ). Fatos, estudos e
   leis citados nos vídeos precisam existir. Na dúvida, fale de forma geral.
4. **Educação financeira, não recomendação de investimento** (exige certificação CVM).
   Valores ilustrativos levam "(valores simulados)" na descrição.
5. **Contra conteúdo em massa (política do YouTube):** variar formatos, ganchos e cenas
   toda semana; cada vídeo precisa ensinar algo útil. O Revisor reprova vídeos que
   pareçam cópia de outro do canal.
6. **Commit e push ao terminar cada etapa** (`git add -A && git commit && git push`),
   com mensagem curta dizendo o que mudou. Se o push falhar, tente de novo; não perca trabalho.
7. Escreva para o dono em português, curto e claro.

## Subagentes (`.claude/agents/`)
Garimpeiro, analista-viral, analista-metricas, roteirista, checador-de-fatos, revisor, seo,
diretor-de-arte, designer, narrador, editor, produtor, publicador. O orquestrador (sessão principal)
os chama em sequência: garimpo → análise viral → pauta → roteiro → fatos → revisão → SEO →
arte/edição → produção → aprovação do dono → publicação diária.

## Roteiros detalhados de cada etapa (`agentes/`)
| Agente | Quando | Arquivo |
|---|---|---|
| Analista | domingo | agentes/1-analista.md |
| Pesquisador | domingo | agentes/2-pesquisador.md |
| Roteirista | domingo | agentes/3-roteirista.md |
| Revisor | domingo | agentes/4-revisor.md |
| Produtor | domingo | agentes/5-produtor.md |
| Publicador | todo dia | agentes/6-publicador.md |

O ciclo de domingo roda 1→5 em sequência e termina pedindo a aprovação do dono.

## Motor de vídeo (`motor/`)
- `sh setup.sh` na raiz instala dependências e baixa a voz (Kokoro, ~120 MB, do GitHub).
- `cd motor && python3 lote.py <lote.json> <voz>` gera os vídeos em `motor/saida/`.
- Formato do roteiro, tipos de cena e ícones: veja `agentes/3-roteirista.md`.
- Prévia antes de renderizar tudo: `SFXLIB=sfx8 python3 script.py <pasta> <voz>` e
  `python3 pixel_render.py <pasta> preview 1.5,4,8` (gera `prev_pixel.png`).

## Limites conhecidos
- vidIQ grátis: **3 envios por dia ao YouTube**; o vídeo sobe na hora do envio (não na hora agendada).
- Créditos de estatística do vidIQ estão zerados até 29/12: use o Windsor para métricas.
- `vidiq_social_post_draft_update` em outros destinos pode apagar o `publishAt` do YouTube:
  sempre reaplique o horário do YouTube antes de publicar.
