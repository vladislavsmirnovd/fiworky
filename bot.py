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


@bot.callback_query_handler(func=lambda data: data.data in ['customer', 'freelancer'])
def first_name_request(data):

    user_id = data.from_user.id
    answer = "Введите свое имя:"
    values = {'user_id': user_id, 'role': data.data}
    send = bot.send_message(user_id, answer)
    bot.register_next_step_handler(send, last_name_request, values=values)


def last_name_request(message, values):

    if not message.content_type == "text":
        return

    values["first_name"] = message.text
    answer = "Введите свою фамилию:"

    send = bot.send_message(values['user_id'], answer)
    bot.register_next_step_handler(send, email_request, values=values)


def email_request(message, values):

    if not message.content_type == "text":
        return

    values["last_name"] = message.text
    answer = "Введите email:"

    send = bot.send_message(values['user_id'], answer)
    bot.register_next_step_handler(send, phone_number_request, values=values)


def phone_number_request(message, values):

    if not message.content_type == "text":
        return

    values["email"] = message.text
    answer = "Введите номер телефона:"

    send = bot.send_message(values['user_id'], answer)
    bot.register_next_step_handler(send, description_request, values=values)


def description_request(message, values):

    if not message.content_type == "text":
        return

    values["phone_number"] = message.text
    answer = "Введите описание:"

    send = bot.send_message(values['user_id'], answer)
    bot.register_next_step_handler(send, company_name_request, values=values)


def company_name_request(message, values):

    if not message.content_type == "text":
        return

    values["description"] = message.text
    answer = "Введите название компании (необязательно):"

    send = bot.send_message(values['user_id'], answer, reply_markup=keyboards.skip())
    if values['role'] == "customer":
        bot.register_next_step_handler(send, finish_customer_registration, values=values)
    else:
        bot.register_next_step_handler(send, field_request, values=values)


def finish_customer_registration(message, values):

    if not message.content_type == "text":
        return

    values['company_name'] = '' if message.text == "Пропустить" else message.text

    try:

        manage.create_customer(values)

    except Exception as e:
        print(e)

    answer = "Регистрация завершена!"

    bot.send_message(values['user_id'], answer, reply_markup=keyboards.customer())


def field_request(message, values):

    if not message.content_type == "text":
        return

    values['company_name'] = '' if message.text == "Пропустить" else message.text
    answer = "Выберите сферу деятельности:"

    send = bot.send_message(values['user_id'], answer, reply_markup=keyboards.scope())
    bot.register_next_step_handler(send, finish_freelancer_registration, values)


def finish_freelancer_registration(message, values):

    if not message.content_type == "text":
        return

    values['field'] = message.text

    try:

        manage.create_freelancer(values)

    except Exception as e:
        print(e)

    answer = "Регистрация завершена!"

    bot.send_message(values['user_id'], answer, reply_markup=keyboards.freelancer())


bot.polling(none_stop=True)
