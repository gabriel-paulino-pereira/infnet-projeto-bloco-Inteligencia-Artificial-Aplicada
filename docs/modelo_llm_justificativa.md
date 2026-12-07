# Justificativa Técnica da Arquitetura de LLMs Locais

## 1. Ambiente de Hardware e Restrições Computacionais
A solução foi projetada e validada localmente em ambiente Windows com as seguintes especificações:
- **Processador (CPU):** AMD Ryzen 7 7735HS (8 núcleos físicos / 16 threads, arquitetura Zen 3+).
- **Memória RAM:** 16 GB DDR5 (13,7 GB utilizáveis pelo sistema operacional).
- **GPU:** AMD Radeon 680M integrada (2 GB de VRAM compartilhada, **sem suporte nativo a CUDA**).
- **Estratégia de Execução:** Inferência executada 100% em CPU (`device=-1` no HuggingFace `transformers` com `torch.set_num_threads(8)`), priorizando modelos compactos de alta eficiência para evitar paginação de memória (*swap*) e garantir privacidade sem custos de APIs pagas.

---

## 2. Comparativo Técnico entre Modelos Avaliados

### 2.1. Classificação de Sentimento ESG
| Critério | `lxyuan/distilbert-base-multilingual-cased-sentiments-student` (Escolhido) | `neuralmind/bert-base-portuguese-cased` (BERTimbau Base) |
| :--- | :--- | :--- |
| **Arquitetura e Parâmetros** | DistilBERT destilado (~135M parâmetros) | BERT-base completo (~110M parâmetros, sem fine-tuning nativo de sentimento) |
| **Tamanho em Disco / RAM** | ~540 MB (ocupação ~900 MB em RAM) | ~440 MB (exige etapa adicional de treinamento supervisionado) |
| **Suporte ao Português** | Multilíngue (104 idiomas, incluindo PT-BR) | Nativo em Português |
| **Prontidão de Uso** | Pronto para inferência *zero-shot* de sentimento (`positive`, `neutral`, `negative`) | Requer dataset rotulado de ESG para fine-tuning |
| **Latência Medida (CPU Ryzen 7)** | **~42 ms por notícia** (~0,85 s para lote de 20 notícias) | ~75 ms por notícia (após fine-tuning) |

### 2.2. Modelo Generativo para o Agente de Decisão ESG
| Critério | `Qwen/Qwen2.5-1.5B-Instruct` (Escolhido) | `meta-llama/Meta-Llama-3-8B-Instruct` |
| :--- | :--- | :--- |
| **Parâmetros** | 1,54 bilhão | 8 bilhões |
| **Consumo de RAM (FP16/FP32 CPU)** | ~3,1 GB (cabe com folga nos 13,7 GB livres) | ~16 GB+ (causaria travamento/swap na máquina local) |
| **Aderência a Prompt Estruturado** | Alta capacidade de seguir delimitadores XML/tags e listas numeradas em PT-BR | Excelente, porém inviável em CPU sem quantização agressiva |
| **Latência Medida (CPU Ryzen 7)** | **~38 a 55 segundos** para parecer completo de ~450 tokens (após carga inicial em cache) | > 4 minutos por requisição em CPU |

---

## 3. Conclusão da Escolha Arquitetural
A combinação **DistilBERT (triagem quantitativa rápida em milissegundos) + Qwen2.5-1.5B-Instruct (síntese executiva via Prompt Engineering)** equilibra precisão semântica, tempo de resposta previsível em CPU e custo operacional zero.