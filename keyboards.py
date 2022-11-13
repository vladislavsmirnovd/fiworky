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
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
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
    # archive_orders = types.KeyboardButton('Архив заказов')
    profile_edit = types.KeyboardButton('Редактировать профиль')
    markup.add(new_order, current_orders, profile_edit)

    return markup


def freelancer():
    """Start keyboard for registered freelancer"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    search_order = types.KeyboardButton('Поиск заказов')
    current_orders = types.KeyboardButton('Текущие заказы')
    # archive_orders = types.KeyboardButton('Архив заказов')
    profile_edit = types.KeyboardButton('Редактировать профиль')
    markup.add(search_order, current_orders, profile_edit)

    return markup


def orders(orders_list: list):
    """Keyboard for orders list"""

    markup = types.InlineKeyboardMarkup()

    for order in orders_list:
        order_id, order_title = order
        markup.add(types.InlineKeyboardButton(text=order_title, callback_data=f"order/{order_id}"))

    return markup


def manage_order(order_id):
    """Keyboard for manage order"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Редактировать заказ', callback_data=f'edit_order/{order_id}'))
    markup.add(types.InlineKeyboardButton(text='Удалить заказ', callback_data=f'remove_order/{order_id}'))

    return markup


def edit_order(order_id):
    """Keyboard for edit order"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Название', callback_data=f'edit_order_title/{order_id}'))
    markup.add(types.InlineKeyboardButton(text='Описание', callback_data=f'edit_order_description/{order_id}'))
    markup.add(types.InlineKeyboardButton(text='Сфера', callback_data=f'edit_order_scope/{order_id}'))
    markup.add(types.InlineKeyboardButton(text='Цена', callback_data=f'edit_order_price/{order_id}'))

    return markup


def response(order_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Откликнуться', callback_data=f'response/{order_id}'))

    return markup


def assign(order_id, freelancer_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Назначить', callback_data=f'assign/{order_id}/{freelancer_id}'))

    return markup


def profile(user_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Имя', callback_data=f'edit_profile_first_name/{user_id}'))
    markup.add(types.InlineKeyboardButton(text='Фамилия', callback_data=f'edit_profile_last_name/{user_id}'))
    markup.add(types.InlineKeyboardButton(text='E-mail', callback_data=f'edit_profile_email/{user_id}'))
    markup.add(types.InlineKeyboardButton(text='Номер телефона', callback_data=f'edit_profile_phone/{user_id}'))
    markup.add(types.InlineKeyboardButton(text='Описание', callback_data=f'edit_profile_description/{user_id}'))

    return markup
