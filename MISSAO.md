# Missão: monetizar canais dark em 2027

## Meta
Entrar no Programa de Parcerias do YouTube (YPP) com o Grana 8-Bit em 2027. Requisitos (um dos dois):
- **1.000 inscritos + 10 milhões de visualizações válidas de Shorts nos últimos 90 dias**, ou
- **1.000 inscritos + 4.000 horas de exibição válidas (vídeos longos) nos últimos 12 meses.**

Visualizações de Shorts não contam como horas de exibição. Por isso a esteira trabalha nos dois caminhos.

## Estratégia
1. **Concentrar em 1 canal** até a esteira rodar sem falhas por 4 semanas seguidas.
   O limite do vidIQ grátis (3 envios/dia) é da conta, não do canal: mais canais dividiriam os mesmos 3 envios.
2. **3 Shorts por dia** (7h30, 12h30, 20h30) para crescer inscritos e testar temas rápido.
3. **1 vídeo longo por semana (6–10 min)** a partir de janeiro: junta os 3–5 temas campeões da semana
   num vídeo maior. É o caminho das 4.000 horas. (O motor precisa de um modo "longo"; ver backlog.)
4. **2º canal (teste)** só depois do passo 1, num nicho vizinho escolhido pelos dados.
5. Fonte de renda além do YPP, sem esperar a monetização: produto digital barato (planilha/e-book)
   e afiliados de livros de finanças, linkados na descrição. Decisão do dono.

## Marcos e indicadores (o Analista atualiza toda semana)
| Marco | Meta | Como medir |
|---|---|---|
| Esteira estável | 4 semanas sem falha de publicação — **0/4 (20/12): YouTube da semana 2 parado (itens 107–121 aguardando decisão do dono)** | fila_youtube.json |
| 100 inscritos | jan/2027 — **8 em 20/12** | YouTube (Windsor) |
| 500 inscritos | mar/2027 | YouTube (Windsor) |
| 1.000 inscritos | 1º semestre 2027 | YouTube (Windsor) |
| 10M views Shorts / 90 dias **ou** 4.000 h | 2027 | YouTube Studio |

Estas datas são metas, não previsões: o Analista reavalia com os números reais.

## Orquestração
- **Orquestrador:** a sessão principal do Claude com o dono. Dispara os agentes, junta os resultados,
  pede aprovação e mantém este arquivo atualizado.
- **Ciclo de domingo:** Analista → Pesquisador → Roteirista → Revisor → Produtor → pedido de aprovação.
- **Publicador diário (6h):** envia 3 Shorts aprovados.
- Tudo que um agente decide vira arquivo no repositório (commit + push). Nenhum agente depende de memória de conversa.

## Backlog
- [ ] Conectar YouTube no Windsor (métricas do Analista)
- [ ] Modo "vídeo longo" no motor (6–10 min, capítulos)
- [ ] Variações visuais novas (para evitar a regra de conteúdo repetitivo)
- [ ] Decidir produto digital / afiliados
