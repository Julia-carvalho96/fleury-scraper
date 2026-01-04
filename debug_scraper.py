import requests
from bs4 import BeautifulSoup

url = 'https://www.fleury.com.br/exames/?busca=&page=1'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.content, 'html.parser')

# Procurar estrutura do HTML
print('=== PROCURANDO ESTRUTURA ===' )
print(f'Total de <a> tags: {len(soup.find_all("a"))}')
print(f'Total de <h3> tags: {len(soup.find_all("h3"))}')

# Procurar por h3 dentro de links
print('\n=== LINKS COM H3 ===' )
for i, a in enumerate(soup.find_all('a')):
    h3 = a.find('h3')
    if h3:
        nome = h3.text.strip()[:40]
        id_attr = a.get('id', 'SEM-ID')
        classe = a.get('class', [])
        print(f'{i}: {nome}... | ID={id_attr} | CLASS={classe}')
        if i >= 5:
            break

# Procurar por divs com classe especial
print('\n=== DIVS ESPECIAIS ===' )
for div in soup.find_all('div', class_=lambda x: x and 'exam' in str(x).lower()):
    print(f'DIV CLASS: {div.get("class")}')
    h3 = div.find('h3')
    if h3:
        print(f'  -> H3: {h3.text.strip()[:40]}')
    if len(soup.find_all('div', class_=lambda x: x and 'exam' in str(x).lower())) > 5:
        break
