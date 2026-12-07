# Data Summary Report — Plataforma de Inteligência ESG & ODS 11 e 12

## 1. Fontes Reais de Dados e Coleta
O projeto utiliza exclusivamente dados públicos extraídos da **Agência Brasil (EBC)**, sem uso de portais externos não rastreados ou bases sintéticas:

1. **Coletor Estático (`src/data/scraping_noticias.py`):**
   - **Fonte:** `https://agenciabrasil.ebc.com.br/meio-ambiente`
   - **Tecnologia:** `Requests` + `BeautifulSoup4` com filtro semântico por palavras-chave ligadas a clima, biodiversidade, resíduos, energia e governança urbana.
   - **Saídas:** `data/raw/noticias_sustentabilidade.csv` e `data/raw/corpus_texto.txt`.
2. **Coletor Dinâmico (`src/data/scraping_dinamico.py`):**
   - **Fonte:** `https://agenciabrasil.ebc.com.br/busca?search_api_fulltext=sustentabilidade%20clima%20meio%20ambiente`
   - **Tecnologia:** `Selenium WebDriver` (Chrome Headless) com espera explícita (`WebDriverWait`) pela renderização dinâmica do DOM.
   - **Saída:** `data/raw/noticias_dinamicas.csv`.

---

## 2. Volumetria e Tratamento dos Dados
- **Registros Brutos Coletados:** A extração estática captura em média **12 a 18 notícias** da editoria de Meio Ambiente, e a busca dinâmica captura **10 a 15 registros** adicionais.
- **Limpeza e Deduplicação (`preparacao_llm.py` e `agente_esg.py`):** Ao consolidar ambas as fontes via `pandas.concat()`, registros duplicados pela chave `Titulo` são removidos (`drop_duplicates`), valores ausentes em `Resumo` são preenchidos e caracteres de controle/HTML são removidos, resultando em um corpus único consolidado de **20 a 28 notícias ESG válidas** serializadas em `data/processed/dataset_llm_prep.json`.

---

## 3. Dicionário de Variáveis
- **`Titulo` (`string`):** Manchete da matéria jornalística.
- **`Resumo` (`string`):** Lide ou texto de apoio extraído da página.
- **`Link` (`string`):** URL completa da publicação original na Agência Brasil.
- **`Editoria` (`string`):** Origem temática (`Meio Ambiente` ou `Busca Dinâmica ESG`).
- **`Sentimento` (`string`):** Rótulo atribuído pelo modelo `DistilBERT` (`Positivo`, `Neutro` ou `Negativo`).
- **`Confianca` (`float`):** Probabilidade associada à classe predita (`0.0` a `1.0`).

---

## 4. Como o Dashboard e os Modelos de IA Utilizam os Dados
Na interface final (`src/pages/5_Dashboard_Final_IA.py`), os dados tratados alimentam três frentes analíticas:
1. **Monitoramento Quantitativo e Lexical:** O `corpus_texto.txt` alimenta a **Nuvem de Palavras (`WordCloud`)** e o **Top 10 de termos mais frequentes**, enquanto o modelo local `lxyuan/distilbert-base-multilingual-cased-sentiments-student` classifica cada notícia e gera os gráficos de distribuição de polaridade ESG.
2. **Agente Inteligente de Decisão (`Qwen/Qwen2.5-1.5B-Instruct`):** O módulo `src/ai/agente_esg.py` agrega os percentuais de sentimento e seleciona as manchetes críticas (`[ALERTA]`) e positivas (`[OPORTUNIDADE]`), injetando-as em um prompt estruturado (`<DADOS_COLETADOS>`) para que o LLM local `Qwen2.5-1.5B-Instruct` gere diagnóstico e recomendações práticas de governança.
3. **Auditoria e Exportação:** O usuário pode inspecionar a tabela filtrada, auditar o prompt exato enviado ao `Qwen` e baixar o parecer técnico em `.txt`.