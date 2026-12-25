import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    keyboard.row("📥 Скачать игру", "🔄 Обновления")
    keyboard.row("📰 Новости", "👥 Сообщество")
    keyboard.row("ℹ️ Об игре")

    bot.send_message(
        message.chat.id,
        "☣️ DEAD WORLD\n\n"
        "Добро пожаловать в мир выживания!\n"
        "Выбери нужный раздел:",
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda message: True)
def menu(message):
    chat_id = message.chat.id
    text = message.text

    if text == "📥 Скачать игру":
        answer = "🚧 Игра пока находится в разработке."
    elif text == "🔄 Обновления":
        answer = "Текущая версия: разработка 0.1"
    elif text == "📰 Новости":
        answer = "📰 Новости разработки скоро появятся!"
    elif text == "👥 Сообщество":
        answer = "Ссылка на сообщество скоро появится."
    elif text == "ℹ️ Об игре":
        answer = (
            "☣️ DEAD WORLD\n"
            "Многопользовательская игра на выживание "
            "в открытом мире."
        )
    else:
        answer = "Выбери раздел в меню кнопок."

    bot.send_message(chat_id, answer)

bot.infinity_polling()
