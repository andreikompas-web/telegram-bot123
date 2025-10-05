import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[
        InlineKeyboardButton("Часы", url="https://docs.google.com/spreadsheets/d/16a8Bd16toQWF5-_HqEO7fj0LJlDhE0k-/edit?usp=sharing"),
        InlineKeyboardButton("График", url="https://docs.google.com/spreadsheets/d/1ImiJDJjYLyVQrG0Y0oIElCoTUPgGobUs/edit?usp=sharing")
    ]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Привет! Вот твои кнопки 👇", reply_markup=reply_markup)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
