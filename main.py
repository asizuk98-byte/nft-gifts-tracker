
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📡 LIVE-лента", callback_data="live")],
        [InlineKeyboardButton("🎁 NFT-подарки", callback_data="gifts")],
        [InlineKeyboardButton("📊 Статистика", callback_data="stats")]
    ]

    await update.message.reply_text(
        "💎 NFT GIFTS TRACKER\n\n"
        "Добро пожаловать!\n"
        "Здесь будет отображаться информация о Telegram NFT.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "live":
        message = (
            "📡 LIVE-ЛЕНТА\n\n"
            "Пока нет полученных событий.\n"
            "Источник событий ещё не подключён."
        )
    elif query.data == "gifts":
        message = "🎁 Раздел NFT-подарков пока готовится."
    else:
        message = "📊 Статистика пока собирается."

    await query.edit_message_text(message)


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не задан!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("NFT Tracker запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
