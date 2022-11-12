import sqlite3


FIELDS = {
        "Developing": 0,
        "Design": 1,
        "Marketing": 2,
    }


def create_connect():
    """Create connection with database"""
    return sqlite3.connect('fiworky.db')


def execute_select(request: str):
    """Use 'execute' method for select request"""
    with create_connect() as conn:
        c = conn.cursor()
        c.execute(request)
        data = c.fetchall()
        conn.commit()

        return data


def execute_select_where(request: str, value):
    """Use 'execute' method for select request with condition"""
    with create_connect() as conn:
        c = conn.cursor()
        c.execute(request, value)
        data = c.fetchall()
        conn.commit()

        return data


def execute_with_values(request: str, values: tuple):
    """Use 'execute' method for insert request"""
    with create_connect() as conn:
        c = conn.cursor()
        c.execute(request, values)
        conn.commit()


def select(table: str, fields: list):
    if not fields:
        request = f"SELECT * FROM {table};"
    else:
        request = "SELECT " + ", ".join(fields) + f" FROM {table};"

    return execute_select(request)


def select_where(table: str, fields: list, condition: dict, operator="="):
    """Create select request with condition and send it"""
    if not fields:
        request = f"SELECT * FROM {table} "
    else:
        request = "SELECT " + ", ".join(fields) + f" FROM {table} "

    request += f"WHERE "

    request, values = add_request_condition(request, condition, operator)

    return execute_select_where(request, tuple(values))


def insert(table: str, fields: list, values: tuple, send=True):
    request = f"INSERT INTO {table} "
    if fields:
        f_count = len(fields)
        request += "(" + ", ".join(fields) + ") "
    else:
        f_count = len(values)

    request += "VALUES (" + "?, "*(f_count-1) + "?);"

    if send:
        execute_with_values(request, values)
    else:
        return request


def delete_where(table: str, condition: dict):
    """Create delete request with condition and send it"""
    request = f"DELETE FROM {table} WHERE "
    request, values = add_request_condition(request, condition)

    execute_with_values(request, tuple(values))


def update_where(table: str, fields_and_values: dict, condition: dict):
    """Create and send update request with condition"""
    request = f"UPDATE {table} SET "

    for i, field in enumerate(fields_and_values):
        request += f"{field} = ?"
        if i == len(fields_and_values) - 1:
            request += " WHERE "
        else:
            request += ", "

    request, values = add_request_condition(request, condition)
    values = list(fields_and_values.values()) + values

    execute_with_values(request, tuple(values))


def add_request_condition(request: str, condition: dict, operator="="):
    """Create and add request condition
    """
    values = []
    for i, cond in enumerate(condition):
        request += f"{cond} {operator} ? "
        values.append(condition[cond])
        if i == len(condition) - 1:
            request += ";"
        else:
            request += "AND "

    return request, values


# # # # # # # # # CREATE # # # # # # # # #
def create_customer(values):
    insert("users", ["id", "first_name", "last_name", "email", "phone_number", "description", "company_name", "role"], (
        values['user_id'],
        values['first_name'],
        values['last_name'],
        values['email'],
        values['phone_number'],
        values['description'],
        values['company_name'],
        0
    ))


def create_freelancer(values):

    insert("users", [], (
        values['user_id'],
        values['first_name'],
        values['last_name'],
        values['email'],
        values['phone_number'],
        values['description'],
        values['company_name'],
        1,
        FIELDS[values['field']]
    ))


def create_order(values):
    insert('orders', ['title', 'description', 'field', 'price', 'customer_id', 'status'], (
        values['title'],
        values['description'],
        FIELDS[values['field']],
        values['price'],
        values['user_id'],
        0
    ))


# # # # # # # # # GET # # # # # # # # #
def get_users():
    """Get all users from db"""
    users = dict()
    for user in select("users", ['id', 'name', "surname"]):
        key = " ".join([user[1], user[2]])
        users[key] = user[0]

    return users


def get_user(user_id):
    return select_where('users', ['first_name', 'role'], {"id": user_id})


def get_orders(fields: list, condition: dict):
    return select_where('orders', fields, condition)


def get_order(order_id):
    return select_where('orders', [], {"rowid": order_id})


# # # # # # # # # DELETE # # # # # # # # #
def delete_user(user_id):
    delete_where("users", {"id": user_id})


def delete_order(order_id):
    delete_where("orders", {"rowid": order_id})


# # # # # # # # # UPDATE # # # # # # # # #
def update_user_rights(user_id, rights):
    """Update user's rights"""
    update_where('users', {"rights": rights}, {"id": user_id})


def update(table, new_values, row_id):
    update_where(table, new_values, {"id": row_id})


def _create_database():
    with create_connect() as conn:
        c = conn.cursor()

        requests = ["""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            description TEXT NOT NULL,
            company_name TEXT,
            role INTEGER CHECK (role IN (0, 1)) NOT NULL,
            field INTEGER CHECK (field IN (0, 1, 2))
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS orders (
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            field INTEGER CHECK (field IN (0, 1, 2)) NOT NULL,
            price TEXT,
            customer_id INTEGER NOT NULL,
            freelancer_id INTEGER,
            status INTEGER CHECK (status IN (0, 1, 2)) NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES users(id) ON DELETE SET NULL,
            FOREIGN KEY (freelancer_id) REFERENCES users(id) ON DELETE SET NULL
        );
        """,
        ]
        # 0 - Customer
        # 1 - Freelancer
        # 0 - IT
        # 1 - Design
        # 2 - Marketing

        for request in requests:
            c.execute(request)
        conn.commit()

