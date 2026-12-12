from dataclasses import dataclass


@dataclass
class OperationWithCardNumber:
    id: int
    card_number_from: int
    card_number_to: int
    money: int
    transfer_datetime: str
