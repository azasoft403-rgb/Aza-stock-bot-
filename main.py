import os
import sqlite3
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
DB = "users.db"


def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY
            )
        """)


def count_users():
    with sqlite3.connect(DB) as con:
        return con.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    with sqlite3.connect(DB) as con:
        con.execute(
            "INSERT OR IGNORE INTO users VALUES (?)",
            (user_id,)
        )

    await update.message.reply_text(
        "🥚 Добро пожаловать в Aza Stock Bot!\n\n"
        "🔔 Ты подписан на уведомления о Steal an Egg!\n\n"
        "/status — статус\n"
        "/stop — отписаться\n"
        "/help — помощь"
    )


async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with sqlite3.connect(DB) as con:
        con.execute(
            "DELETE FROM users WHERE user_id = ?",
            (update.effective_user.id,)
        )

    await update.message.reply_text(
        "🔕 Ты отписался от уведомлений."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"🤖 Aza Stock Bot работает!\n"
        f"👥 Подписчиков: {count_users()}"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 Команды:\n"
        "/start — подписаться\n"
        "/stop — отписаться\n"
        "/status — статус\n"
        "/help — помощь"
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не установлен")

    init_db()

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stop", stop))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))

    print("Aza Stock Bot started!")
    app.run_polling()


if __name__ == "__main__":
    main()