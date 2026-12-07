# Mapeamento do Ciclo CRISP-DM — Plataforma de Inteligência ESG

Este documento formaliza a aplicação das 6 fases do **CRISP-DM (Cross-Industry Standard Process for Data Mining)** no projeto, complementando os artefatos do **TDSP** (`project_charter.md` e `data_summary_report.md`):

| Fase CRISP-DM | Entregáveis e Implementação no Projeto | Arquivos / Módulos |
| :--- | :--- | :--- |
| **1. Business Understanding** | Definição do problema de monitoramento de riscos socioambientais (ODS 11 e 12) e dos KPIs (IRS e IAS). | `docs/project_charter.md` |
| **2. Data Understanding** | Exploração da estrutura HTML/DOM da Agência Brasil (editoria Meio Ambiente e busca dinâmica) e dicionário de variáveis. | `docs/data_summary_report.md` |
| **3. Data Preparation** | Coleta estática (`BeautifulSoup`), coleta dinâmica (`Selenium` + `WebDriverWait`), deduplicação, limpeza textual e geração de `corpus_texto.txt` e `dataset_llm_prep.json`. | `src/data/scraping_noticias.py`, `src/data/scraping_dinamico.py`, `src/data/preparacao_llm.py` |
| **4. Modeling** | Classificação de sentimento ESG com `DistilBERT` local e engenharia de prompts com `Qwen/Qwen2.5-1.5B-Instruct` para tomada de decisão. | `src/ai/agente_esg.py`, `docs/modelo_llm_justificativa.md` |
| **5. Evaluation** | Validação de contratos REST (`Pydantic`), testes de exceções HTTP (`400`, `404`, `422`, `500`, `503`, `504`), medição de latência em CPU e auditoria de prompts. | `src/api/main.py`, `src/pages/3_API_FastAPI.py` |
| **6. Deployment** | Disponibilização local replicável com backend `FastAPI` desacoplado e dashboard multipáginas interativo em `Streamlit`. | `src/app.py`, `src/pages/5_Dashboard_Final_IA.py`, `README.md` |