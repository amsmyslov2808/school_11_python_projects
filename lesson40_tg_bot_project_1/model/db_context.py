from model.repositories.cards_repository import CardsRepository
from model.repositories.operations_repository import OperationsRepository
from model.repositories.users_repository import UsersRepository


# Хранит репозитории и предоставляет к ним доступ сервисам.
class DBContext:
    __cards_repository: CardsRepository
    __operations_repository: OperationsRepository
    __users_repository: UsersRepository

    def __init__(self):
        self.__cards_repository = CardsRepository()
        self.__operations_repository = OperationsRepository()
        self.__users_repository = UsersRepository()

    def get_cards_repository(self):
        return self.__cards_repository

    def get_operations_repository(self):
        return self.__operations_repository

    def get_users_repository(self):
        return self.__users_repository
