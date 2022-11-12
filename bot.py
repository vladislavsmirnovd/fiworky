import telebot
import config
import manage
import keyboards

bot = telebot.TeleBot(config.TOKEN)

# 738986112 vlad

@bot.message_handler(commands=['start'])
def start(message):

    user_id = message.from_user.id
    # check is user in database
    user = manage.get_user(user_id)
    if user:
        pass
    else:
        answer = f"Добро пожаловать {message.from_user.first_name}! Вам нужно зарегистрироваться:"
        bot.send_message(user_id, answer, reply_markup=keyboards.start(False))

    bot.send_message(user_id, "Я Влад и я люблю шоколад")

bot.polling(none_stop=True)
