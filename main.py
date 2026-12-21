
import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

def menu():
    keyboard = [
        [InlineKeyboardButton("🥚 Egg Wiki", callback_data="wiki"),
         InlineKeyboardButton("💰 Калькулятор дохода", callback_data="income")],
        [InlineKeyboardButton("🧬 Fusion Calculator", callback_data="fusion"),
         InlineKeyboardButton("🎁 Рандомайзер", callback_data="random")],
        [InlineKeyboardButton("📚 База питомцев", callback_data="pets"),
         InlineKeyboardButton("🏆 Рейтинг", callback_data="rating")]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🥚 Добро пожаловать в Aza Egg Bot!\n\n"
        "Выбери нужный раздел:",
        reply_markup=menu()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    sections = {
        "wiki": "🥚 EGG WIKI\n\nЗдесь будет информация обо всех яйцах Steal an Egg.",
        "income": "💰 КАЛЬКУЛЯТОР ДОХОДА\n\nСкоро здесь появится расчёт дохода питомцев.",
        "fusion": "🧬 FUSION CALCULATOR\n\nЗдесь будут рецепты фьюза.",
        "pets": "📚 БАЗА ПИТОМЦЕВ\n\nЗдесь будет информация обо всех питомцах.",
        "rating": "🏆 РЕЙТИНГ\n\nЗдесь появится таблица лидеров.",
        "random": "🎁 РАНДОМАЙЗЕР\n\nТебе выпал случайный приз:\n" + random.choice(
            ["Обычное яйцо 🥚", "Редкий питомец 💎", "Легендарный питомец 🔥"]
        )
    }

    await query.edit_message_text(
        sections.get(query.data, "Раздел не найден."),
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="home")]
        ])
    )

    if query.data == "home":
        await query.edit_message_text(
            "🥚 Aza Egg Bot\n\nВыбери нужный раздел:",
            reply_markup=menu()
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не установлен")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    print("Aza Egg Bot started!")
    app.run_polling()

if __name__ == "__main__":
    main()
