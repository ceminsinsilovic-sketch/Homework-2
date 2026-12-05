# Books to Scrape Parser

Учебный парсер книг с https://books.toscrape.com/ на Python с использованием requests и BeautifulSoup. Обходит страницы каталога и переводит цены из фунтов в рубли по условному курсу 110 RUB/GBP.

## Запуск

```bash
pip install -r requirements.txt
python parser.py
```

Парсер проверяет HTTP-ответы, HTML, наличие названий и цен, корректность чисел и повторное посещение страниц.
