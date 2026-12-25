from model.entities.operation import Operation
from model.entities.operation_with_card_number import OperationWithCardNumber
import sqlite3
from contextlib import closing


class OperationsRepository:
    # Открывает подключение к базе данных.
    def __get_connection(self):
        connection = sqlite3.connect("model/db_files/nesber.db")
        connection.row_factory = sqlite3.Row
        return connection

    # Добавляет перевод в историю операций.
    def add_new_operation(self, operation: Operation):
        with closing(self.__get_connection()) as connection:

            connection.execute(
                """
                INSERT INTO operations_history 
                (card_id_from, card_id_to, money, transfer_datetime)
                VALUES
                (?,?,?,?)
                """,
                (
                    operation.card_id_from,
                    operation.card_id_to,
                    operation.money,
                    operation.transfer_datetime,
                ),
            )
            connection.commit()

    # Возвращает до 30 последних переводов пользователя.
    def get_last_30_operations_for_user(self, user_id: int):
        # Два JOIN нужны, чтобы получить номера карт отправителя и получателя.
        # В историю входят и исходящие, и входящие переводы пользователя.
        with closing(self.__get_connection()) as connection:
            data = connection.execute(
                """
                SELECT 
                oph.id,
                cf.card_number AS card_number_from,
                ct.card_number AS card_number_to,
                oph.money,
                oph.transfer_datetime 

                FROM operations_history AS oph
                JOIN cards AS cf 
                ON oph.card_id_from = cf.id
                JOIN cards AS ct
                ON oph.card_id_to = ct.id

                WHERE cf.user_id=? or ct.user_id=?

                ORDER BY oph.id DESC

                LIMIT 30
                """,
                (
                    user_id,
                    user_id,
                ),
            ).fetchall()

            return [OperationWithCardNumber(**dict(item)) for item in data]
