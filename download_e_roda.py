import os
import subprocess
import sys

print("\n" + "="*60)
print(" FLEURY SCRAPER - SETUP AUTOMATICO")
print("="*60)

# Passo 1: Clonar o repositorio
print("\n[1/4] Clonando repositorio...")
os.system('git clone https://github.com/Julia-carvalho96/fleury-scraper.git')

# Passo 2: Entrar na pasta
os.chdir('fleury-scraper')
print("\n[2/4] Instalando dependencias...")
os.system('pip install selenium webdriver-manager pandas requests beautifulsoup4 lxml')

# Passo 3: Editar o MAX_PAGES
print("\n[3/4] Configurando script para extrair todas as paginas...")
with open('fleury_scraper_selenium.py', 'r', encoding='utf-8') as f:
    conteudo = f.read()

conteudo = conteudo.replace('MAX_PAGES = 5', 'MAX_PAGES = 346')

with open('fleury_scraper_selenium.py', 'w', encoding='utf-8') as f:
    f.write(conteudo)

print("\n[4/4] Tudo pronto! Abrindo PyCharm...")
print("\n" + "="*60)
print(" SETUP CONCLUIDO!")
print("="*60)
print("\n Abra PyCharm e:")
print(" 1. File > Open")
print(" 2. Selecione a pasta 'fleury-scraper'")
print(" 3. Click direito em 'fleury_scraper_selenium.py'")
print(" 4. Click em 'Run fleury_scraper_selenium'")
print("\n Pronto! O script rodara e extraira todos os 346 exames!")
print("\n" + "="*60 + "\n")

