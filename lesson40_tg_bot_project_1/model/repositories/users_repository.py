from model.entities.user import User
import sqlite3
from contextlib import closing


class UsersRepository:
    def __get_connection(self):
        connection = sqlite3.connect("model/db_files/nesber.db")
        # Имена столбцов станут ключами в dict(data) при создании User.
        connection.row_factory = sqlite3.Row
        return connection

    def add_new_user(self, user: User):
        with closing(self.__get_connection()) as connection:

            connection.execute(
                """
                INSERT INTO users (chat_id, full_name, birth_date, phone_number)
                VALUES(?,?,?,?)
                """,
                (user.chat_id, user.full_name, user.birth_date, user.phone_number),
            )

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

    # По chat_id из Telegram можно найти запись без внутреннего ID пользователя.
    def get_user_by_chat_id(self, chat_id: int):
        with closing(self.__get_connection()) as connection:
            data = connection.execute(
                """
                    SELECT * FROM users WHERE chat_id=?
                    """,
                (chat_id,),
            ).fetchone()

            if data is None:
                return None

            return User(**dict(data))
