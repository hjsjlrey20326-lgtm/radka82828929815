import telebot
import subprocess
import os

TOKEN = os.environ.get("8418023178:AAGiuUT9ReRT-_OQQK3f5k7EQ-hRVdL6H68")
ADMIN_ID = int(os.environ.get("8487072742"))

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: message.chat.id == ADMIN_ID)
def handle_message(message):
    try:
        result = subprocess.getoutput(message.text)
        bot.send_message(ADMIN_ID, result[:4000])
    except Exception as e:
        bot.send_message(ADMIN_ID, f"Ошибка: {e}")

print("Бот запущен!")
bot.polling()
