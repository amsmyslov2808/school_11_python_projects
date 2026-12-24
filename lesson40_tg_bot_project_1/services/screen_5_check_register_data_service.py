from model.db_context_instance import db
from model.entities.user import User


def register_user(chat_id: int, full_name: str, birth_date: str, phone_number: str):
    user = User(0, chat_id, full_name, birth_date, phone_number)

    db.get_users_repository().add_new_user(user)
