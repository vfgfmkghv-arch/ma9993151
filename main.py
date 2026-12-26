import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

app = Flask(__name__)

@app.route("/")
def home():
    return "Football Predictions Bot is running!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽ أهلاً بك في بوت توقعات المباريات!\n"
        "قريباً ستصلك توقعات المباريات العالمية."
    )

def run_web():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN is missing")

    threading.Thread(target=run_web, daemon=True).start()

    bot = Application.builder().token(token).build()
    bot.add_handler(CommandHandler("start", start))
    bot.run_polling()

if __name__ == "__main__":
    main()
