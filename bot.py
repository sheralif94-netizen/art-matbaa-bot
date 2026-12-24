import os, sqlite3, logging
from datetime import datetime, timezone
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ConversationHandler, ContextTypes, filters

TOKEN = os.environ['BOT_TOKEN']
ADMIN_CHAT_ID = os.getenv('ADMIN_CHAT_ID', '')
DB_PATH = os.getenv('DB_PATH', 'orders.db')
SERVICES = ['📚 Kitob va jurnal', '🖼 Banner', '💳 Vizitka', '🖨 Boshqa xizmat']
NAME, PHONE, SERVICE, DETAILS = range(4)
logging.basicConfig(level=logging.INFO)

def db_init():
    with sqlite3.connect(DB_PATH) as db:
        db.execute('CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT, telegram_id INTEGER, username TEXT, name TEXT, phone TEXT, service TEXT, details TEXT)')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Assalomu alaykum! ART MATBAA DESIGN botiga xush kelibsiz!\n📍 Qarshi shahri, Obldor ro‘parasi\n☎️ 87 331 96 96\nBuyurtma berish uchun /order ni bosing.\nBekor qilish: /cancel')

async def order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Ism-sharifingizni yozing:')
    return NAME

async def name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['name'] = update.message.text.strip()[:150]
    await update.message.reply_text('Telefon raqamingizni yozing (masalan, +998901234567):')
    return PHONE

async def phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['phone'] = update.message.text.strip()[:60]
    await update.message.reply_text('Xizmat turini tanlang:', reply_markup=ReplyKeyboardMarkup([[s] for s in SERVICES], resize_keyboard=True, one_time_keyboard=True))
    return SERVICE

async def service(update: Update, context: ContextTypes.DEFAULT_TYPE):
    selected = update.message.text.strip()
    if selected not in SERVICES:
        await update.message.reply_text('Iltimos, tugmalardan birini tanlang.')
        return SERVICE
    context.user_data['service'] = selected
    await update.message.reply_text('Buyurtma tafsilotlarini yozing: tiraj, o‘lcham, rang, muddat va boshqa talablar.', reply_markup=ReplyKeyboardRemove())
    return DETAILS

async def details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    d = context.user_data
    detail = update.message.text.strip()[:3000]
    with sqlite3.connect(DB_PATH) as db:
        cursor = db.execute('INSERT INTO orders(created_at, telegram_id, username, name, phone, service, details) VALUES(?,?,?,?,?,?,?)', (datetime.now(timezone.utc).isoformat(), update.effective_user.id, update.effective_user.username or '', d['name'], d['phone'], d['service'], detail))
        order_id = cursor.lastrowid
    summary = f'🆕 Buyurtma #{order_id}\nIsm: {d["name"]}\nTelefon: {d["phone"]}\nXizmat: {d["service"]}\nTafsilot: {detail}\nTelegram ID: {update.effective_user.id}'
    if ADMIN_CHAT_ID:
        try:
            await context.bot.send_message(chat_id=int(ADMIN_CHAT_ID), text=summary)
        except Exception:
            logging.exception('Admin notification failed; order is saved in database')
    await update.message.reply_text(f'✅ Buyurtmangiz #{order_id} qabul qilindi! Xodimimiz siz bilan bog‘lanadi.\nYangi buyurtma: /order')
    context.user_data.clear()
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text('Buyurtma bekor qilindi. Qayta boshlash: /order', reply_markup=ReplyKeyboardRemove())
    return ConversationHandler.END

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('/start — ma’lumot\n/order — buyurtma berish\n/cancel — bekor qilish\n/help — yordam')

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logging.error('Unhandled error: %s', context.error)

def main():
    db_init()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(ConversationHandler(entry_points=[CommandHandler('order', order)], states={NAME:[MessageHandler(filters.TEXT & ~filters.COMMAND, name)], PHONE:[MessageHandler(filters.TEXT & ~filters.COMMAND, phone)], SERVICE:[MessageHandler(filters.TEXT & ~filters.COMMAND, service)], DETAILS:[MessageHandler(filters.TEXT & ~filters.COMMAND, details)]}, fallbacks=[CommandHandler('cancel', cancel)]))
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('help', help_cmd))
    app.add_error_handler(error_handler)
    app.run_polling(drop_pending_updates=True)

if __name__ == '__main__':
    main()
