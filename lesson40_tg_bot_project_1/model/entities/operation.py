from dataclasses import dataclass


@dataclass
class Operation:
    id: int
    card_id_from: int
    card_id_to: int
    money: int
    transfer_datetime: str
