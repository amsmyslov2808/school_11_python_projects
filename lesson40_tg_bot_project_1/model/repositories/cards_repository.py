from model.entities.card import Card

import sqlite3
from contextlib import closing


class CardsRepository:
    # Открывает подключение к базе данных.
    def __get_connection(self):
        connection = sqlite3.connect("model/db_files/nesber.db")
        connection.row_factory = sqlite3.Row
        return connection

    # Добавляет запись о новой карте.
    def add_new_card(self, card: Card):
        with closing(self.__get_connection()) as connection:

            connection.execute(
                """
                    INSERT INTO cards (user_id, card_number, balance)
                    VALUES (?, ?, ?)
                    """,
                (card.user_id, card.card_number, card.balance),
            )
            connection.commit()

    # Возвращает все карты пользователя.
    def get_all_cards_for_user(self, user_id: int):
        with closing(self.__get_connection()) as connection:
            data = connection.execute(
                """
                SELECT * FROM cards WHERE user_id=?
                """,
                (user_id,),
            ).fetchall()

            # Для каждой строки ** передаёт поля по имени, например Card(id=1, ...).
            return [Card(**dict(item)) for item in data]

    # Ищет карту по её ID.
    def get_card_by_id(self, id: int):
        with closing(self.__get_connection()) as connection:
            data = connection.execute(
                """
                    SELECT * FROM cards WHERE id=?
                """,
                (id,),
            ).fetchone()

            if data is None:
                return None

            return Card(**dict(data))

    # Суммирует баланс всех карт пользователя.
    def get_total_money_for_user(self, user_id: int):
        with closing(self.__get_connection()) as connection:
            data = connection.execute(
                """
                SELECT SUM(balance) AS total FROM cards WHERE user_id=?
                """,
                (user_id,),
            ).fetchone()

            if data is None:
                return 0

            # Если карт нет, SUM возвращает NULL, который Python читает как None.
            return data["total"]
