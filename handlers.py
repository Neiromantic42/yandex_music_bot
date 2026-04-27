from telegram import Update
from telegram.ext import ContextTypes

from yandex import get_track_info


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Отправь ссылку на трек Яндекс.Музыки"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 Просто отправь ссылку вида:\n"
        "https://music.yandex.ru/album/.../track/..."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if "music.yandex" not in text:
        await update.message.reply_text("Пришли ссылку на Яндекс.Музыку 🎵")
        return

    msg = await update.message.reply_text("⏳ Ищу трек...")

    info = get_track_info(text)

    await msg.edit_text(info, parse_mode="Markdown")