# Scrappers

Scrapes a website defined in `sites.json` using Selenium (supports clicking “next” pages).  
Writes the scraped items to `results/<site>.txt`.
Scraper used: `Selenium WebDriver` with `Google Chrome`.

## Run

First time:

```bash
cd /Users/janhanoh/Desktop/Development/scrappers
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run:

```bash
source .venv/bin/activate
python main.py quotes
```
