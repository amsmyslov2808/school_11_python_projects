from dataclasses import dataclass


@dataclass
class User:
    id: int
    chat_id: int
    full_name: str
    birth_date: str
    phone_number: str
