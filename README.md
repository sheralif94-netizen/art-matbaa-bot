# ART MATBAA DESIGN — Telegram buyurtma boti

Bu Python Telegram bot /start, /order, /cancel va /help buyruqlarini qo‘llaydi. Buyurtmalar SQLite bazasiga yoziladi; ADMIN_CHAT_ID sozlangan bo‘lsa, administratorga xabar yuboriladi.

## Xavfsizlik
BotFather tokenini hech qachon GitHubga yuklamang. Oldin oshkor bo‘lgan tokenni BotFather /revoke orqali almashtiring. `.env` fayli GitHubga yuklanmaydi.

## GitHubga yuklash (Android)
Repositoryda `uploading an existing file` havolasini bosing. Ushbu arxivni telefoningizda ochib, `bot.py`, `requirements.txt`, `.gitignore`, `.env.example`, `README.md` fayllarini yuklang. ZIP faylning o‘zini yuklamang. Commit changes ni bosing.

## Render Background Worker (pullik xizmat bo‘lishi mumkin)
1. dashboard.render.com da New > Background Worker ni tanlang.
2. GitHub repositoryni ulang; Python runtime ni tanlang.
3. Build: `pip install -r requirements.txt`; Start: `python bot.py`.
4. Environment secrets: `BOT_TOKEN` (yangi token), `ADMIN_CHAT_ID` (o‘zingizning raqamli Telegram chat ID).
5. Buyurtmalar saqlanishi uchun persistent disk ulang va mount path `/var/data` bo‘lsin; `DB_PATH=/var/data/orders.db` sozlang. Agar persistent disk mavjud bo‘lmasa, SQLite fayli yo‘qolishi mumkin. Bunday holatda PostgreSQL kabi doimiy ma'lumotlar bazasiga o‘tish kerak.
6. Deploy qiling va botga /start, /order yozib sinang. Administrator avval botga /start yuborgan bo‘lishi kerak.

Bot 24/7 ishlashi uchun worker ishlayotgan bo‘lishi, tarifda to‘xtatish cheklovi bo‘lmasligi va disk saqlanishi kerak. Hosting narxlarini ulashdan oldin tekshiring.
