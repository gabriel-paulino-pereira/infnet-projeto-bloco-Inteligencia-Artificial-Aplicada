# Project Charter — Plataforma de Inteligência ESG & ODS 11 e 12

## 1. Problema de Negócio e Contexto Estratégico
Gestores públicos e equipes de governança corporativa (ESG) precisam monitorar continuamente eventos climáticos extremos, riscos urbanos, políticas ambientais e práticas de consumo/produção sustentável. O acompanhamento manual do noticiário é lento e reativo, dificultando a prevenção de impactos alinhados à **Agenda 2030 da ONU**, especificamente aos **ODS 11 (Cidades e Comunidades Sustentáveis)** e **ODS 12 (Consumo e Produção Responsáveis)**.

**Solução Proposta:** Plataforma ponta a ponta de Ciência de Dados que coleta notícias reais da editoria de Meio Ambiente e buscas temáticas da Agência Brasil, quantifica a polaridade socioambiental via LLM local (`DistilBERT`) e aciona um Agente Inteligente (`Qwen2.5-1.5B-Instruct` com *Prompt Engineering*) para gerar diagnósticos e planos de mitigação.

---

## 2. Metas do Projeto e Indicadores (KPIs) Acompanhados pelo Gestor
Por meio do dashboard executivo, o gestor passa a acompanhar indicadores objetivos vinculados aos **ODS 11 e 12**:

1. **Índice de Risco Socioambiental Urbano (IRS — ODS 11):** Percentual de notícias classificadas com sentimento **Negativo** (alertas sobre temporais, enchentes, queimadas, poluição ou falhas de infraestrutura urbana). *Meta de alerta:* acionar plano preventivo sempre que o IRS ultrapassar **35%** da amostra monitorada.
2. **Índice de Avanço Sustentável (IAS — ODS 11 e 12):** Percentual de notícias classificadas com sentimento **Positivo** (investimentos em energia limpa, reciclagem, preservação e políticas públicas).
3. **Taxa de Cobertura e Deduplicação do Pipeline:** Manter **100% de deduplicação** por título entre as fontes estática e dinâmica, com confiança média de classificação neural superior a **0,45**.
4. **Latência Operacional da API:** Tempo de resposta inferior a **100 ms** no endpoint de classificação unitária (`/processar_texto`) e geração de parecer estratégico local em menos de **60 segundos** (`/agente_decisao`).

---

## 3. Alinhamento entre Dados, IA, Prompt Engineering e Negócio
- **Coleta Temática Direcionada:** A extração focada na editoria de Meio Ambiente e busca por palavras-chave climáticas/urbanas garante que o corpus reflita estritamente temas ESG.
- **Prompt Engineering com Ancoragem (`Context Grounding`):** O agente recebe as métricas calculadas e as manchetes reais dentro de tags `<DADOS_COLETADOS>`, aplicando *Role Prompting* e *Structured Output* para evitar alucinações e entregar recomendações práticas.

---

## 4. Ciclo Completo de Ciência de Dados (TDSP / CRISP-DM)
1. **Entendimento do Negócio:** Definição do escopo ESG, KPIs e alinhamento aos ODS 11 e 12.
2. **Aquisição e Entendimento dos Dados:** Extração estática (`BeautifulSoup`) e dinâmica (`Selenium` com `WebDriverWait`) documentadas no `data_summary_report.md`.
3. **Preparação dos Dados:** Limpeza de tags HTML, deduplicação, geração de `corpus_texto.txt` e serialização em `dataset_llm_prep.json`.
4. **Modelagem e Integração de IA:** Classificação neural com `DistilBERT` e raciocínio estruturado com `Qwen2.5-1.5B-Instruct` expostos via `FastAPI`.
5. **Implantação e Visualização:** Dashboard multipáginas em `Streamlit` com análise lexical (nuvem de palavras), gráficos de sentimento e parecer auditável do agente.