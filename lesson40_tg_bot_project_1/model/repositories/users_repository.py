from model.entities.user import User
import sqlite3
from contextlib import closing


class UsersRepository:
    # Открывает подключение к базе данных.
    def __get_connection(self):
        connection = sqlite3.connect("model/db_files/nesber.db")
        # Имена столбцов станут ключами в dict(data) при создании User.
        connection.row_factory = sqlite3.Row
        return connection

    # Добавляет запись о новом пользователе.
    def add_new_user(self, user: User):
        with closing(self.__get_connection()) as connection:

            # SQLite подставляет значения из кортежа вместо знаков ? по порядку.
            connection.execute(
                """
                INSERT INTO users (chat_id, full_name, birth_date, phone_number)
                VALUES(?,?,?,?)
                """,
                (user.chat_id, user.full_name, user.birth_date, user.phone_number),
            )
            connection.commit()

    # Обновляет данные пользователя по его ID.
    def update_user_by_id(self, user: User, id: int):
        with closing(self.__get_connection()) as connection:

            connection.execute(
                """
                UPDATE users SET 
                chat_id=?, 
                full_name=?,
                birth_date=?,
                phone_number=?
                WHERE id=?
                """,
                (user.chat_id, user.full_name, user.birth_date, user.phone_number, id),
            )
            connection.commit()

    # Ищет пользователя по его ID в базе.
    def get_user_by_id(self, id: int):
        with closing(self.__get_connection()) as connection:
            data = connection.execute(
                """
                SELECT * FROM users WHERE id=?
                """,
                (id,),
            ).fetchone()

            if data is None:
                return None

            return User(**dict(data))

    # Ищет пользователя по ID чата в Telegram.
    def get_user_by_chat_id(self, chat_id: int):
        with closing(self.__get_connection()) as connection:
            data = connection.execute(
                """
                    SELECT * FROM users WHERE chat_id=?
                    """,
                # Запятая создаёт кортеж из одного элемента для параметра запроса.
                (chat_id,),
            ).fetchone()

            if data is None:
                return None

            return User(**dict(data))
