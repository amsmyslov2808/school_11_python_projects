from dataclasses import dataclass


# При чтении истории к переводу подставляются номера обеих карт.
@dataclass
class OperationWithCardNumber:
    id: int
    card_number_from: int
    card_number_to: int
    money: int
    transfer_datetime: str
