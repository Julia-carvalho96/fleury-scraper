# 🎯 FLEURY SCRAPER - PASSO A PASSO

## OPÇÃO 1: SUPER RÁPIDO (Recomendado)

### Passo 1: Clone o Repositório
```
git clone https://github.com/Julia-carvalho96/fleury-scraper.git
cd fleury-scraper
```

### Passo 2: Instale as Dependências
```
pip install selenium webdriver-manager pandas
```

### Passo 3: Abra no PyCharm
1. Abra **PyCharm**
2. Clique em: **File** → **Open** 
3. Selecione a pasta: `fleury-scraper` (que você acabou de clonar)
4. Espere carregar

### Passo 4: Edite o Script (Opcional)
1. No lado esquerdo, duplo-clique: `fleury_scraper_selenium.py`
2. Procure por: `MAX_PAGES = 5` (linha ~10)
3. Mude para: `MAX_PAGES = 346`
4. Pressione: **Ctrl+S** para salvar

### Passo 5: Execute
1. Click direito em: `fleury_scraper_selenium.py`
2. Clique em: **Run 'fleury_scraper_selenium'**
3. OU pressione: **Shift + F10**

🎉 **PRONTO!** O script começará a extrair os dados!

---

## Resultado
- **Tempo:** ~2-4 horas (dependendo da internet)
- **Arquivo gerado:** `fleury_exames_sinonimos.csv`
- **Conteúdo:** Todos os 346 exames do Fleury com sinônimos

---

## O que o Script Faz
✅ Abre um navegador real (Chrome)
✅ Acessa cada página do Fleury
✅ Extrai nome do exame, sinônimos e URL
✅ Salva tudo em um arquivo CSV (Excel)

