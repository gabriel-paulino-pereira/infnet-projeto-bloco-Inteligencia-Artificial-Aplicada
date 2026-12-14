import os
import re
import json
import pandas as pd


def preparar_dataset_llm():
    caminhos = [
        os.path.join("data", "raw", "noticias_sustentabilidade.csv"),
        os.path.join("data", "raw", "noticias_dinamicas.csv")
    ]

    dfs = [pd.read_csv(c) for c in caminhos if os.path.exists(c) and os.path.getsize(c) > 0]
    if not dfs:
        print("Nenhum CSV válido encontrado para sanitização.")
        return

    df = pd.concat(dfs, ignore_index=True).drop_duplicates(subset=["Titulo"]).copy()
    df["Resumo"] = df["Resumo"].fillna("")

    documentos = []
    for idx, linha in df.iterrows():
        texto_bruto = f"{linha['Titulo']}. {linha['Resumo']}"
        texto_limpo = re.sub(r"<[^>]+>", "", texto_bruto)
        texto_limpo = re.sub(r"\s+", " ", texto_limpo).strip()

        documentos.append({
            "id": len(documentos) + 1,
            "texto": texto_limpo,
            "tamanho_caracteres": len(texto_limpo),
            "tarefas_recomendadas": [
                "Sumarização",
                "Classificação de Sentimento",
                "Q&A"
            ]
        })

    os.makedirs(os.path.join("data", "processed"), exist_ok=True)
    caminho_json = os.path.join("data", "processed", "dataset_llm_prep.json")
    with open(caminho_json, "w", encoding="utf-8") as f:
        json.dump(documentos, f, ensure_ascii=False, indent=2)

    print(f"Sucesso: {len(documentos)} documentos ESG sanitizados e salvos em '{caminho_json}'.")


if __name__ == "__main__":
    preparar_dataset_llm()

def processar_corpus_para_llm(*args, **kwargs):
    preparar_dataset_llm()
    caminho_json = os.path.join("data", "processed", "dataset_llm_prep.json")
    with open(caminho_json, "r", encoding="utf-8") as f:
        return json.load(f)