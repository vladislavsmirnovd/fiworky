import telebot
import config
import manage

bot = telebot.TeleBot(config.TOKEN)

# 738986112 vlad


@bot.message_handler(commands=['start'])
def start(message):

    user_id = message.from_user.id
    print(manage.get_user(user_id))
    bot.send_message(user_id, "Я Влад и я люблю шоколад")


bot.polling(none_stop=True)
