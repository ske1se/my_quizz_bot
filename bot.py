import telebot
import time

TOKEN = "8839165135:AAGWGLua5NWWXsh9__x-a777JX5jgYIM7Wg"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "✅ БОТ РАБОТАЕТ!")

@bot.message_handler(commands=['quiz'])
def quiz(message):
    keyboard = telebot.types.InlineKeyboardMarkup()
    btn1 = telebot.types.InlineKeyboardButton("8", callback_data="0")
    btn2 = telebot.types.InlineKeyboardButton("9", callback_data="1")
    btn3 = telebot.types.InlineKeyboardButton("7", callback_data="2")
    btn4 = telebot.types.InlineKeyboardButton("10", callback_data="3")
    keyboard.row(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, "Сколько планет в Солнечной системе?", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: True)
def answer(call):
    if call.data == "0":
        bot.send_message(call.message.chat.id, "✅ Правильно!")
    else:
        bot.send_message(call.message.chat.id, "❌ Неправильно! Ответ: 8")
    bot.answer_callback_query(call.id)

print("✅ Бот запущен!")
bot.infinity_polling()
