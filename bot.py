import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters

logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO)

TOKEN = os.environ.get("BOT_TOKEN", "8969171575:AAGH8kNlmBrOfPtnPbim7fzhhd8Mlj6fEr8")
PROXY_URL = os.environ.get("TG_PROXY")

async def start(update: Update, _):
    await update.message.reply_text("Я живой! Пиши что угодно — отвечу.")

async def echo(update: Update, _):
    text = update.message.text
    logging.info(f"@{update.effective_user.username}: {text}")
    await update.message.reply_text(f"Ты написал: {text}")

def main():
    builder = Application.builder().token(TOKEN)
    if PROXY_URL:
        builder.proxy_url(PROXY_URL)
        logging.info(f"Прокси: {PROXY_URL}")
    app = builder.build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    logging.info("Бот запущен...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
