from dataclasses import dataclass


@dataclass
class Card:
    id: int
    user_id: int
    card_number: str
    balance: int
