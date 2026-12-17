from model.db_context_instance import db


def find_user_by_chat_id(chat_id: int):
    return db.get_users_repository().get_user_by_chat_id(chat_id)
