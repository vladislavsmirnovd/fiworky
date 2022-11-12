import telebot
import config
import manage
import keyboards
import check

bot = telebot.TeleBot(config.TOKEN)
# 738986112 vlad


@bot.message_handler(commands=['start'])
def start(message):

    user_id = message.from_user.id
    # check is user in database
    user = manage.get_user(user_id)
    if user:

        # if user is freelancer user[0][1] return True
        if user[0][1]:
            bot.send_message(user_id, "Меню исполнителя:", reply_markup=keyboards.freelancer())
        else:
            bot.send_message(user_id, "Меню заказчика:", reply_markup=keyboards.customer())

    else:
        answer = f"Добро пожаловать {message.from_user.first_name}! Вам нужно зарегистрироваться:"
        bot.send_message(user_id, answer, reply_markup=keyboards.start(False))


@bot.message_handler(func=lambda message: message.text == "Создать новый заказ")
def new_order(message):

    user_id = message.from_user.id
    if not(check.is_user_customer(user_id)):
        return

    answer = "Введите название задания:"
    values = {"user_id": user_id}

    send = bot.send_message(user_id, answer)
    bot.register_next_step_handler(send, order_description_request, values=values)


@bot.message_handler(func=lambda message: message.text == "Текущие заказы")
def currently_orders(message):

    user_id = message.from_user.id
    if not(check.is_user_customer(user_id)):
        return

    answer = "Текущие заказы:"
    orders = manage.get_orders(["rowid", "title"], {"customer_id": user_id})

    bot.send_message(user_id, answer, reply_markup=keyboards.orders(orders))


@bot.callback_query_handler(func=lambda data: data.data.startswith("order/"))
def order_review(data):

    user_id = data.from_user.id

    order = manage.get_order(int(data.data[-1]))[0]

    if check.is_user_customer(user_id):
        answer = f"*{order[0]}\n{order[2]}\n{order[3] if order[3] else 'По договренности'}*\n{order[1]}\n"
        answer += f"*В процессе*" if order[-1] else "*Поиск исполнителя*"
        bot.send_message(user_id, answer, parse_mode="MarkdownV2", reply_markup=keyboards.manage_order(data.data[-1]))


@bot.callback_query_handler(func=lambda data: data.data.startswith("remove_order/"))
def remove_order(data):

    user_id = data.from_user.id
    order_id = data.data[-1]

    try:
        manage.delete_order(order_id)
        bot.delete_message(user_id, data.message.id)
    except Exception as e:
        print(e)
    else:
        bot.send_message(user_id, "Задание удалено!")


@bot.callback_query_handler(func=lambda data: data.data.startswith("edit_order/"))
def edit_order(data):

    user_id = data.from_user.id
    order_id = data.data[-1]

    bot.edit_message_reply_markup(user_id, data.message.id, reply_markup=keyboards.edit_order(order_id))


@bot.callback_query_handler(func=lambda data: data.data in ['customer', 'freelancer'])
def registration(data):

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


def order_description_request(message, values):

    if not message.content_type == "text":
        return

    values["title"] = message.text
    answer = "Введите описание задания:"

    send = bot.send_message(values['user_id'], answer)
    bot.register_next_step_handler(send, order_field_request, values)


def order_field_request(message, values):

    if not message.content_type == "text":
        return

    values["description"] = message.text
    answer = "Выберите сферу деятельности:"

    send = bot.send_message(values['user_id'], answer, reply_markup=keyboards.scope())
    bot.register_next_step_handler(send, order_price_request, values)


def order_price_request(message, values):

    if not message.content_type == "text":
        return

    values["field"] = message.text
    answer = "Укажите бюджет:"

    send = bot.send_message(values['user_id'], answer, reply_markup=keyboards.skip())
    bot.register_next_step_handler(send, finish_order_creating, values)


def finish_order_creating(message, values):

    if not message.content_type == "text":
        return

    values["price"] = message.text if message.text != "Пропустить" else None

    try:
        manage.create_order(values)
    except Exception as e:
        print(e)

    answer = "Задание опубликовано!"
    bot.send_message(values['user_id'], answer, reply_markup=keyboards.customer())


bot.polling(none_stop=True)
