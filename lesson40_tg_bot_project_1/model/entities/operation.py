from dataclasses import dataclass


# При записи перевода карты указываются по их ID в базе.
@dataclass
class Operation:
    id: int
    card_id_from: int
    card_id_to: int
    money: int
    transfer_datetime: str
