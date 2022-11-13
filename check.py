import manage


def is_user_customer(user_id):

    role = manage.select_where("users", ["role"], {"id": user_id})[0][0]
    # if user is customer role is 0
    return False if role else True
