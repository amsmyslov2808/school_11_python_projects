from model.db_context_instance import db


# Связывает чат Telegram с учётной записью в базе.
def find_user_by_chat_id(chat_id: int):
    return db.get_users_repository().get_user_by_chat_id(chat_id)


# Для расчёта баланса используется ID пользователя в базе.
def get_total_money_for_user(user_id: int):
    return db.get_cards_repository().get_total_money_for_user(user_id)
