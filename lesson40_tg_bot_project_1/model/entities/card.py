from dataclasses import dataclass


@dataclass
class Card:
    id: int
    # Это поле ссылается на id владельца в таблице users.
    user_id: int
    card_number: str
    balance: int
