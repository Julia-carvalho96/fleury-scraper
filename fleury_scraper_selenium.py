import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime

# CONFIGURACOES
BASE_URL = "https://www.fleury.com.br/exames"
MAX_PAGES = 346
DELAY = 0.5

def scrape_page_selenium(driver, page_num):
    try:
        url = f"{BASE_URL}/?busca=&page={page_num}"
        driver.get(url)
        
        # Esperar elementos carregar
        time.sleep(2)
        
        page_exames = []
        
        # Tentar encontrar elementos com H3 (exames)
        try:
            # Procurar por elementos que contenham h3
            items = driver.find_elements(By.XPATH, "//a[contains(@id, 'item-text-list-page')]")
            
            for item in items:
                try:
                    h3 = item.find_element(By.TAG_NAME, "h3")
                    heading_text = h3.text.strip()
                    url_exame = item.get_attribute("href") or ""
                    
                    # Procurar por sinonimos
                    sinonimos = ""
                    full_text = item.text
                    if "Outros nomes:" in full_text:
                        start = full_text.find("Outros nomes:") + len("Outros nomes:")
                        end = full_text.find("Preparo", start)
                        if end == -1:
                            sinonimos_part = full_text[start:]
                        else:
                            sinonimos_part = full_text[start:end]
                        sinonimos = sinonimos_part.strip()
                    
                    if heading_text:
                        page_exames.append({
                            'Exame Principal': heading_text,
                            'Outros Nomes': sinonimos,
                            'URL': url_exame
                        })
                except:
                    continue
                    
        except Exception as e:
            print(f"Erro ao procurar itens na página {page_num}: {e}")
        
        return page_exames
        
    except Exception as e:
        print(f"Erro na página {page_num}: {e}")
        return []

# INICIAR
print(f"Iniciando scraping de {MAX_PAGES} páginas com Selenium...")
print(f"Horário: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*70)

# Configurar Chrome headless
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')

try:
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    exames_data = []
    for page in range(1, min(MAX_PAGES + 1, 6)):  # Testar primeiras 5 páginas
        if page % 1 == 0:
            print(f"[{page:3d}/{MAX_PAGES}] Processando... Total: {len(exames_data)}")
        
        page_data = scrape_page_selenium(driver, page)
        exames_data.extend(page_data)
        time.sleep(DELAY)
    
    print("="*70)
    print(f"CONCLUIDO! Total de exames: {len(exames_data)}")
    print(f"Horário: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Salvar CSV
    df = pd.DataFrame(exames_data)
    df.to_csv('fleury_exames_sinonimos.csv', index=False, encoding='utf-8')
    print(f"\nArquivo salvo: fleury_exames_sinonimos.csv")
    print(f"Shape do DataFrame: {df.shape}")
    print(f"\nESTATISTICAS:")
    print(f"Exames com sinonimos: {(df['Outros Nomes'].str.len() > 0).sum()}")
    print(f"Exames sem sinonimos: {(df['Outros Nomes'].str.len() == 0).sum()}")
    
finally:
    driver.quit()
