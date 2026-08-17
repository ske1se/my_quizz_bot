import telebot
import os

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "✅ Бот живой!")

@bot.message_handler(commands=['quiz'])
def quiz(message):
    kb = telebot.types.InlineKeyboardMarkup()
    kb.row(
        telebot.types.InlineKeyboardButton("8", callback_data="0"),
        telebot.types.InlineKeyboardButton("9", callback_data="1"),
        telebot.types.InlineKeyboardButton("7", callback_data="2"),
        telebot.types.InlineKeyboardButton("10", callback_data="3")
    )
    bot.send_message(message.chat.id, "Сколько планет в Солнечной системе?", reply_markup=kb)

@bot.callback_query_handler(func=lambda call: True)
def answer(call):
    if call.data == "0":
        bot.send_message(call.message.chat.id, "✅ Правильно!")
    else:
        bot.send_message(call.message.chat.id, "❌ Неправильно! Ответ: 8")
    bot.answer_callback_query(call.id)

print("✅ Бот запущен!")
bot.infinity_polling()
