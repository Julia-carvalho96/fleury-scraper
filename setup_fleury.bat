@echo off
echo.
echo ============================================================
echo FLEURY SCRAPER - Setup Automatico
echo ============================================================
echo.
echo Passo 1: Criando pasta para o projeto...
cd %USERPROFILE%\Desktop
mkdir fleury-scraper-projeto 2>nul
cd fleury-scraper-projeto

echo.
echo Passo 2: Clonando repositorio do GitHub...
git clone https://github.com/Julia-carvalho96/fleury-scraper.git .

echo.
echo Passo 3: Instalando dependencias (Selenium, Pandas, etc)...
pip install selenium webdriver-manager pandas requests beautifulsoup4 lxml

echo.
echo Passo 4: Abrindo a pasta no Explorer...
start .

echo.
echo ============================================================
echo PRONTO! A pasta foi criada em: %USERPROFILE%\Desktop\fleury-scraper-projeto
echo.
echo PROXIMO PASSO:
echo 1. Abra PyCharm
echo 2. Clique em File > Open
echo 3. Selecione a pasta: C:\Users\VotoSeu\Desktop\fleury-scraper-projeto
echo 4. Click direito em 'fleury_scraper_selenium.py'
echo 5. Click em 'Run fleury_scraper_selenium'
echo.
echo O script comecara a rodar automaticamente!
echo ============================================================
pause
