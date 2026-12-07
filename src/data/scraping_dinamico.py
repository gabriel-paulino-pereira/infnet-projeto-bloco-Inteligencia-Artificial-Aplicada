import os
import re
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URLS_DINAMICAS = [
    "https://agenciabrasil.ebc.com.br/tags/mudancas-climaticas",
    "https://agenciabrasil.ebc.com.br/tags/sustentabilidade"
]


def coletar_noticias_dinamicas():
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=chrome_options)
    registros = []
    titulos_vistos = set()

    try:
        wait = WebDriverWait(driver, 15)

        for url in URLS_DINAMICAS:
            driver.get(url)
            # Aguarda explicitamente o carregamento dinâmico dos links de notícias no DOM
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "a[href*='/noticia/']")))

            # Rola a página para acionar carregamento dinâmico (lazy load)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

            links_elementos = driver.find_elements(By.CSS_SELECTOR, "a[href*='/noticia/']")

            for el in links_elementos:
                try:
                    titulo = re.sub(r"\s+", " ", el.text.strip())
                    link = el.get_attribute("href") or ""

                    if len(titulo) >= 22 and titulo not in titulos_vistos:
                        titulos_vistos.add(titulo)
                        registros.append({
                            "Titulo": titulo,
                            "Resumo": "Notícia temática extraída dinamicamente via Selenium (Tags Clima/Sustentabilidade).",
                            "Link": link,
                            "Editoria": "Tags Dinâmicas ESG"
                        })
                except Exception:
                    continue
    finally:
        driver.quit()

    os.makedirs(os.path.join("data", "raw"), exist_ok=True)
    caminho_csv = os.path.join("data", "raw", "noticias_dinamicas.csv")
    df = pd.DataFrame(registros)
    df.to_csv(caminho_csv, index=False, encoding="utf-8")
    print(f"Coleta dinâmica (Selenium + WebDriverWait) concluída: {len(df)} registros salvos em {caminho_csv}.")
    return df


if __name__ == "__main__":
    coletar_noticias_dinamicas()