import os
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup

URLS_ESTATICAS = [
    ("Meio Ambiente", "https://agenciabrasil.ebc.com.br/meio-ambiente"),
    ("Clima & Cidades", "https://agenciabrasil.ebc.com.br/geral")
]

PALAVRAS_CHAVE_ESG = [
    "clima", "climática", "climático", "ambiental", "ambiente", "sustentabilidade",
    "sustentável", "desmatamento", "amazônia", "cerrado", "pantanal", "biodiversidade",
    "carbono", "emissões", "energia", "solar", "eólica", "reciclagem", "resíduos",
    "lixo", "saneamento", "água", "seca", "enchente", "temporal", "chuva", "poluição",
    "urbana", "urbano", "mobilidade", "transporte", "floresta", "queimada", "incêndio",
    "ibama", "icmbio", "cop", "ods", "esg", "preservação", "ecológico", "fauna", "flora"
]


def eh_relevante_esg(texto: str) -> bool:
    texto_lower = texto.lower()
    return any(palavra in texto_lower for palavra in PALAVRAS_CHAVE_ESG)


def coletar_noticias_estaticas():
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    registros = []
    titulos_vistos = set()

    for editoria, url in URLS_ESTATICAS:
        try:
            resposta = requests.get(url, headers=headers, timeout=15)
            resposta.raise_for_status()
            soup = BeautifulSoup(resposta.text, "html.parser")

            for tag_a in soup.find_all("a", href=True):
                href = tag_a["href"]
                if "/noticia/" not in href:
                    continue

                titulo = re.sub(r"\s+", " ", tag_a.get_text(strip=True))
                if len(titulo) < 22 or titulo in titulos_vistos:
                    continue

                # Na editoria Meio Ambiente aceita todas; na Geral exige palavra-chave ESG
                if editoria == "Meio Ambiente" or eh_relevante_esg(titulo):
                    titulos_vistos.add(titulo)
                    link = href if href.startswith("http") else f"https://agenciabrasil.ebc.com.br{href}"

                    pai = tag_a.find_parent(["article", "div"])
                    tag_p = pai.find("p") if pai else None
                    resumo = re.sub(r"\s+", " ", tag_p.get_text(strip=True)) if tag_p else f"Matéria sobre {editoria} coletada na Agência Brasil."

                    registros.append({
                        "Titulo": titulo,
                        "Resumo": resumo,
                        "Link": link,
                        "Editoria": editoria
                    })
        except Exception as e:
            print(f"Aviso ao acessar {url}: {e}")

    os.makedirs(os.path.join("data", "raw"), exist_ok=True)
    caminho_csv = os.path.join("data", "raw", "noticias_sustentabilidade.csv")
    df = pd.DataFrame(registros)
    df.to_csv(caminho_csv, index=False, encoding="utf-8")

    caminho_txt = os.path.join("data", "raw", "corpus_texto.txt")
    with open(caminho_txt, "w", encoding="utf-8") as f:
        for item in registros:
            f.write(f"{item['Titulo']}. {item['Resumo']}\n")

    print(f"Coleta estática concluída: {len(df)} notícias ESG salvas em {caminho_csv} e {caminho_txt}.")
    return df


if __name__ == "__main__":
    coletar_noticias_estaticas()