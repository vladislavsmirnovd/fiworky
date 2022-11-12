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
    markup = types.ReplyKeyboardMarkup()
    markup.add(types.KeyboardButton('Пропустить'))
    return markup


def scope():
    """Keyboard for scope selection"""
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add(types.KeyboardButton('Developing'))
    markup.add(types.KeyboardButton('Design'))
    markup.add(types.KeyboardButton('Marketing'))

    return markup


def customer():
    """Keyboard for customer"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    new_order = types.KeyboardButton('Создать новый заказ')
    current_orders = types.KeyboardButton('Текущие заказы')
    archive_orders = types.KeyboardButton('Архив заказов')
    profile_edit = types.KeyboardButton('Редактировать профиль')
    markup.add(new_order, current_orders, archive_orders, profile_edit)

    return markup


def freelancer():
    """Start keyboard for registered freelancer"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    search_order = types.KeyboardButton('Поиск заказов')
    current_orders = types.KeyboardButton('Текущие заказы')
    archive_orders = types.KeyboardButton('Архив заказов')
    profile_edit = types.KeyboardButton('Редактировать профиль')
    markup.add(search_order, current_orders, archive_orders, profile_edit)

    return markup
