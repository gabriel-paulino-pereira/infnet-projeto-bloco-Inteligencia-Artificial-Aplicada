# Plataforma de Inteligência ESG & ODS 11 e 12 — Ciclo Completo de Ciência de Dados e IA

(txt com link de apresentação em /docs)

Aplicação ponta a ponta de Ciência de Dados Aplicada e Engenharia de Inteligência Artificial desenvolvida para monitoramento socioambiental e apoio à tomada de decisão em **Governança Corporativa (ESG)**, alinhada aos **ODS 11 (Cidades e Comunidades Sustentáveis)** e **ODS 12 (Consumo e Produção Responsáveis)** da Agenda 2030.

---

## Arquitetura e Ciclo de Ciência de Dados (CRISP-DM / TDSP)

1. **Aquisição de Dados (`src/data/`):**
   - `scraping_noticias.py`: Coleta estática na editoria de Meio Ambiente da Agência Brasil (`Requests` + `BeautifulSoup4`) com filtro semântico ESG e exportação para CSV e `corpus_texto.txt`.
   - `scraping_dinamico.py`: Coleta dinâmica via `Selenium WebDriver` (Headless) utilizando espera explícita (`WebDriverWait`).
2. **Preparação e Sanitização (`src/data/preparacao_llm.py`):**
   - Limpeza de tags HTML, deduplicação por título e serialização em `data/processed/dataset_llm_prep.json`.
3. **Backend RESTful & Validação (`src/api/main.py`):**
   - API em `FastAPI` com `Response Models` (`Pydantic`) e tratamento explícito de exceções HTTP (`400`, `404`, `422`, `500`, `503`, `504`).
4. **Modelos de IA Locais & Prompt Engineering (`src/ai/agente_esg.py`):**
   - **Classificação Analítica:** `lxyuan/distilbert-base-multilingual-cased-sentiments-student` para polaridade ESG (`Positivo`, `Neutro`, `Negativo`).
   - **Agente Inteligente de Decisão:** `Qwen/Qwen2.5-1.5B-Instruct` operado com *Role Prompting*, *Context Grounding* e *Structured Output*.
5. **Dashboard Executivo Interativo (`src/app.py` e `src/pages/`):**
   - Interface multipáginas em `Streamlit`, culminando em `5_Dashboard_Final_IA.py` (métricas de coleta, gráficos de sentimento, nuvem de palavras do `corpus_texto.txt`, auditoria de prompt e parecer do agente).

---

## Como Executar Localmente (Passo a Passo)

1. **Clonar o repositório e acessar a pasta do projeto:**
   
   git clone [https://github.com/gabriel-paulino-pereira/infnet-projeto-bloco-Inteligencia-Artificial-Aplicada.git](https://github.com/gabriel-paulino-pereira/infnet-projeto-bloco-Inteligencia-Artificial-Aplicada.git)

   cd infnet-projeto-5bloco-ia-tp4

3. Criar e ativar o ambiente virtual (venv):

   python -m venv venv
   .\venv\Scripts\Activate.ps1

4. Instalar as dependências (arquivo em UTF-8):
   
   pip install -r requirements.txt

5. Executar os coletores de dados (opcional, uma base já acompanha o repositório):

   python src/data/scraping_noticias.py
   python src/data/scraping_dinamico.py
   python src/data/preparacao_llm.py

6. Iniciar o servidor FastAPI (Terminal 1):

   uvicorn src.api.main:app --reload

      Aviso sobre a primeira execução: Na primeira inicialização e primeira chamada ao agente (/agente_decisao), a biblioteca transformers fará o download automático dos pesos dos modelos DistilBERT (~540 MB) e Qwen2.5-1.5B-Instruct (~3,09 GB) para o cache local do HuggingFace. Nas execuções seguintes, o carregamento ocorre diretamente do disco.

7. Iniciar o Dashboard Streamlit (Terminal 2):

   streamlit run src/app.py
