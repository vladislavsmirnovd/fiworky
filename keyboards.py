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