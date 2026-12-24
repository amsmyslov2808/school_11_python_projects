from dataclasses import dataclass


@dataclass
class User:
    # id связывает пользователя с картами, а chat_id помогает найти его по /start.
    id: int
    chat_id: int
    full_name: str
    birth_date: str
    phone_number: str
