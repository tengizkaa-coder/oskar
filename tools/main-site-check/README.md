# Проверки основного сайта

Запустите `python3 tools/main-site-check/static-check.py` для проверки ссылок и номеров на страницах каталога.

Для браузерной проверки нужен Playwright и локальный сервер (`python3 -m http.server 4189`). Затем запустите `node tools/main-site-check/order-check.cjs` и повторите с `MOBILE=1`. Опционально задайте `PLAYWRIGHT_PATH`, `CHROME_PATH` и `BASE_URL`.
