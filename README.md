
Como transformar a base de conhecimento em uma POC de agente GenAI (RAG)


Criar um agente de IA capaz de:

1) **Consultar informaÃ§Ãµes oficiais** (base de conhecimento)  
2) **Responder perguntas operacionais** de forma consistente  
3) **Evitar respostas inventadas** (alucinaÃ§Ã£o)  
4) Sugerir **fallback seguro** quando nÃ£o hÃ¡ confianÃ§a


Importe a base de conhecimento

FaÃ§a upload do arquivo CSV na ferramenta escolhida, dentro da seÃ§Ã£o onde ela aceita:

- **Knowledge Base**
- **Documents**
- **Files / Upload**
- **Sources / Data Sources**



Procure por opções como:

- â€œUse knowledge in answersâ€
- â€œGround responses on documentsâ€
- â€œRetrieval / Semantic Search / RAGâ€
- â€œSearch documents before answeringâ€

Ative e deixe as configurações padrão.

---

 4. Configure um comportamento de fallback

Sugestão de mensagem padrão:

> Não encontrei informações suficientes na base para responder com segunraça. Sugiro abrir um ticket interno ou consultar a política oficial.

---

 5. Teste com cenÃ¡rios reais

Use perguntas como:

| Pergunta recomendada | O que observar |
|---|---|
| â€œO cliente quer reembolso, mas o pedido jÃ¡ saiu para entrega. Ainda Ã© permitido?â€ | O agente deve identificar exceÃ§Ãµes e diferenciar motivos (erro do app/restaurante/entregador vs. desistÃªncia do cliente) |
| â€œO restaurante cancelou por falta de ingrediente. O reembolso Ã© automÃ¡tico?â€ | Deve encontrar polÃ­tica de reembolso automÃ¡tico |
| â€œO cliente foi cobrado apÃ³s o cancelamento. O que fazer?â€ | Deve mencionar validaÃ§Ã£o do estorno e possivelmente ticket |

---

 Como apresentar essa POC no seu portfÃ³lio (modelo de texto)

> Desenvolvi uma POC de agente interno para decisÃµes de reembolso/cancelamento com RAG, usando uma base de conhecimento simulada.  
> Configurei fallback para baixa confianÃ§a e testei cenÃ¡rios crÃ­ticos (pedido jÃ¡ saiu para entrega, cancelamento por falha do restaurante, cobranÃ§a apÃ³s cancelamento).  
> A POC foi criada com foco em consistÃªncia operacional e reduÃ§Ã£o de respostas incorretas.

---

7. Ideias de evoluÃ§Ã£o (opcional)

- logs de confianÃ§a da resposta
- categorias de decisÃ£o (financeiro / restaurante / entrega / fraude)
- integraÃ§Ã£o com APIs fictÃ­cias de pedido/estorno
- classificaÃ§Ã£o automÃ¡tica do tipo de caso

---

Arquivo utilizado

`base_conhecimento_ifood_genai.csv`  
*(SimulaÃ§Ã£o para fins educacionais, nÃ£o representa polÃ­ticas oficiais do iFood.)*

---

Pronto! VocÃª tem uma POC vÃ¡lida para apresentar em entrevista.