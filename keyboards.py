from telebot import types


def start(is_registered):
    """Keyboard for start command"""
    if not is_registered:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(text='Я заказчик', callback_data='customer'))
        markup.add(types.InlineKeyboardButton(text='Я фрилансер', callback_data='freelancer'))
        return markup
    else:
        pass


def skip():
    """Keyboard for company switch"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton('Пропустить'))

    return markup


def scope():
    """Keyboard for scope selection"""
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Developing', callback_data='dev'))
    markup.add(types.InlineKeyboardButton(text='Design', callback_data='des'))
    markup.add(types.InlineKeyboardButton(text='Marketing', callback_data='mar'))

    return markup


def customer_keyboard():
    """Start keyboard for registered customer"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    new_order = types.KeyboardButton('Создать новый заказ')
    current_orders = types.KeyboardButton('Текущие заказы')
    archive_orders = types.KeyboardButton('Архив заказов')
    profile_edit = types.KeyboardButton('Редактировать профиль')
    markup.add(new_order, current_orders, archive_orders, profile_edit)

    return markup


def freelancer_keyboard():
    """Start keyboard for registered freelancer"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    search_order = types.KeyboardButton('Поиск заказов')
    current_orders = types.KeyboardButton('Текущие заказы')
    archive_orders = types.KeyboardButton('Архив заказов')
    profile_edit = types.KeyboardButton('Редактировать профиль')
    markup.add(search_order, current_orders, archive_orders, profile_edit)

    return markup


def order_list(list):
    markup = types.InlineKeyboardMarkup()
    for i in list:
        id, name = list(i.items())[0]
        markup.add(types.InlineKeyboardButton(text=name, callback_data=f'order/{id}'))

    return markup


def order_edit():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Редактировать заказ', callback_data='edit'))
    markup.add(types.InlineKeyboardButton(text='Удалить заказ', callback_data='remove'))

    return markup


def profile_edit():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Имя', callback_data='firstname'))
    markup.add(types.InlineKeyboardButton(text='Фамилия', callback_data='lastname'))
    markup.add(types.InlineKeyboardButton(text='E-mail', callback_data='email'))
    markup.add(types.InlineKeyboardButton(text='Номер телефона', callback_data='phone'))
    markup.add(types.InlineKeyboardButton(text='Описание', callback_data='describtion'))

    return markup