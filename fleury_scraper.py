import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from urllib.parse import urljoin
from datetime import datetime

# CONFIGURACOES
BASE_URL = "https://www.fleury.com.br/exames"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}
DELAY = 0.3  # segundos entre requisicoes
MAX_PAGES = 346
ITENS_PER_PAGE = 10

# FUNCAO PARA SCRAPING
def scrape_page(page_num):
    try:
        url = f"{BASE_URL}/?busca=&page={page_num}"
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        exame_items = soup.find_all('a', {'id': lambda x: x and 'item-text-list-page' in x})
        
        page_exames = []
        for item in exame_items:
            try:
                heading = item.find('h3')
                heading_text = heading.get_text(strip=True) if heading else ''
                url_exame = item.get('href', '')
                
                if url_exame and not url_exame.startswith('http'):
                    url_exame = urljoin(BASE_URL, url_exame)
                
                full_text = item.get_text(separator=' | ')
                sinonimos = ''
                
                if 'Outros nomes:' in full_text:
                    start = full_text.find('Outros nomes:') + len('Outros nomes:')
                    end = full_text.find('Preparo', start)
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
            except Exception as e:
                continue
        
        return page_exames
        
    except Exception as e:
        print(f"Erro na pagina {page_num}: {e}")
        return []

# LOOP PRINCIPAL
exames_data = []
print(f"Iniciando scraping de {MAX_PAGES} paginas...")
print(f"Horario: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*70)

for page in range(1, MAX_PAGES + 1):
    if page % 20 == 0 or page == 1:
        print(f"[{page:3d}/{MAX_PAGES}] Processando... Total: {len(exames_data)}")
    
    page_data = scrape_page(page)
    exames_data.extend(page_data)
    time.sleep(DELAY)

print("="*70)
print(f"CONCLUIDO! Total de exames: {len(exames_data)}")
print(f"Horario: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# CONVERTER E SALVAR
df = pd.DataFrame(exames_data)
df.to_csv('fleury_exames_sinonimos.csv', index=False, encoding='utf-8')
print(f"\nArquivo salvo: fleury_exames_sinonimos.csv")
print(f"Shape do DataFrame: {df.shape}")

# ESTATISTICAS
print(f"\nESTATISTICAS:")
print(f"Exames com sinonimos: {(df['Outros Nomes'].str.len() > 0).sum()}")
print(f"Exames sem sinonimos: {(df['Outros Nomes'].str.len() == 0).sum()}")
