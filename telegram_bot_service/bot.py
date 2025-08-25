import logging
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
    KeyboardButton
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from telegram_bot_service.config import TELEGRAM_TOKEN, PAGE_SIZE
from telegram_bot_service.service.api_client import get_jobs, get_job_detail

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[KeyboardButton("📋 Ishlar ro‘yxatini ko‘rish")]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "🤖 Xush kelibsiz!\n\nIshlar ro‘yxatini ko‘rish uchun pastdagi tugmadan foydalaning.",
        reply_markup=reply_markup
    )



async def list_jobs_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Reply keyboard tugmasidan bosilganda to‘g‘ridan-to‘g‘ri 1-sahifa ochiladi
    query = update.message
    jobs = get_jobs()
    if not jobs:
        await query.reply_text("❌ Hozircha ish o‘rinlari mavjud emas.")
        return

    start = 0
    end = PAGE_SIZE
    jobs_page = jobs[start:end]

    keyboard = [
        [InlineKeyboardButton(job["title"], callback_data=f"job_{job['id']}")]
        for job in jobs_page
    ]

    nav = []
    if end < len(jobs):
        nav.append(InlineKeyboardButton("⏭ Keyingi", callback_data="page_2"))

    if nav:
        keyboard.append(nav)

    await query.reply_text(
        "📋 Ishlar ro‘yxati (sahifa 1):",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )



async def list_jobs(query, page: int = 1):
    jobs = get_jobs()
    if not jobs:
        await query.edit_message_text("❌ Hozircha ish o‘rinlari mavjud emas.")
        return

    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE
    jobs_page = jobs[start:end]

    keyboard = [
        [InlineKeyboardButton(job["title"], callback_data=f"job_{job['id']}")]
        for job in jobs_page
    ]

    nav = []
    if page > 1:
        nav.append(InlineKeyboardButton("⏮ Oldingi", callback_data=f"page_{page-1}"))
    if end < len(jobs):
        nav.append(InlineKeyboardButton("⏭ Keyingi", callback_data=f"page_{page+1}"))

    if nav:
        keyboard.append(nav)

    await query.edit_message_text(
        f"📋 Ishlar ro‘yxati (sahifa {page}):",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data.startswith("page_"):
        page = int(query.data.split("_")[1])
        await list_jobs(query, page)

    elif query.data.startswith("job_"):
        job_id = int(query.data.split("_")[1])
        job = get_job_detail(job_id)
        if job:
            text = (
                f"🏢 Kompaniya: {job['company']}\n"
                f"💼 Lavozim: {job['title']}\n"
                f"🌍 Joylashuv: {job.get('location', 'Noma’lum')}\n"
                f"💰 Maosh: {job.get('salary', 'Ko‘rsatilmagan')}\n\n"
                f"🔗 Batafsil: {job.get('url', 'Link mavjud emas')}"
            )
            await query.edit_message_text(text)
        else:
            await query.edit_message_text("❌ Ma’lumot topilmadi.")


# ========== MAIN ==========
def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Text("📋 Ishlar ro‘yxatini ko‘rish"), list_jobs_command))
    app.add_handler(CallbackQueryHandler(button_handler))

    app.run_polling()


if __name__ == "__main__":
    main()
