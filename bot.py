import os
from dotenv import load_dotenv
load_dotenv()


import logging

from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

from handlers import start, help_command, handle_message


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)


def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")

    if not token:
        raise ValueError("Нужно задать TELEGRAM_BOT_TOKEN")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot started...")
    app.run_polling()


if __name__ == "__main__":
    main()