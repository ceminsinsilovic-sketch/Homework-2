import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

URL = "https://books.toscrape.com/"
RATE = 110  # Условный курс фунта к рублю
TIMEOUT = 10

if RATE <= 0:
    raise ValueError("Некорректный курс валюты")

session = requests.Session()
session.headers.update({"User-Agent": "BookParser/1.0"})
visited = set()
total = 0

while URL:
    if URL in visited:
        print("Обнаружена повторяющаяся страница")
        break
    visited.add(URL)

    try:
        response = session.get(URL, timeout=TIMEOUT)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Ошибка запроса: {error}")
        break

    if not response.content:
        print("Получен пустой ответ")
        break
    if "text/html" not in response.headers.get("Content-Type", ""):
        print("Ответ не является HTML")
        break

    soup = BeautifulSoup(response.content, "html.parser")
    books = soup.select("article.product_pod")
    if not books:
        print("Книги не найдены")
        break

    for book in books:
        title = book.select_one("h3 a")
        price = book.select_one(".price_color")
        if title is None or price is None:
            continue
        name = title.get("title", "").strip()
        if not name or not price.text.strip().startswith("£"):
            continue
        try:
            value = float(price.text.strip().replace("£", ""))
        except ValueError:
            continue
        if not 0 < value < float("inf"):
            continue
        print(f"{name} — {value * RATE:.2f} RUB")
        total += 1

    next_page = soup.select_one("li.next a")
    URL = urljoin(URL, next_page["href"]) if next_page and next_page.get("href") else None

session.close()
print(f"Всего обработано книг: {total}")
