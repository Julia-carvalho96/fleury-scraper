# fleury-scraper

Web scraper para extrair exames e sinonimos do site Fleury. Estruturado para rodar facilmente em **PyCharm** ou **GitHub Codespaces**.

## Funcionalidade

- Faz scraping de todas as páginas de exames do site Fleury
- Extrai nome do exame principal e sinônimos
- Salva os dados em um arquivo CSV
- Implementa rate limiting para respeitar o servidor

## Requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/Julia-carvalho96/fleury-scraper.git
cd fleury-scraper
```

### 2. Crie um ambiente virtual (recomendado)

**No PyCharm:**
- IDE detecta automaticamente e sugere criar venv
- Ou: `python -m venv venv`
- Ativa: `source venv/bin/activate` (Mac/Linux) ou `venv\\Scripts\\activate` (Windows)

**No GitHub Codespaces:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## Execução

### PyCharm
1. Abra o projeto no PyCharm
2. Configure o Python Interpreter (Settings > Project > Python Interpreter > Add)
3. Click direito em `fleury_scraper.py` > Run

### GitHub Codespaces
```bash
python fleury_scraper.py
```

### Terminal (qualquer ambiente)
```bash
python fleury_scraper.py
```

## Saída

O script gera um arquivo CSV: `fleury_exames_sinonimos.csv`

**Colunas do CSV:**
- `Exame Principal`: Nome principal do exame
- `Outros Nomes`: Sinônimos separados por pipe (|)
- `URL`: Link para a página do exame

## Configurações

Você pode ajustar no arquivo `fleury_scraper.py`:

```python
DELAY = 0.3          # segundos entre requisições (para não sobrecarregar servidor)
MAX_PAGES = 346      # número de páginas a fazer scraping
```

## ⚠️ Aviso Legal

Este script deve ser usado respeitando:
- Termos de Serviço do site Fleury
- robots.txt da página
- Rate limiting (não sobrecarregue o servidor)

## Autor

Criado por [@Julia-carvalho96](https://github.com/Julia-carvalho96)
