from bot_instance import bot

from telebot import types
from telebot.states.sync.context import StateContext

from ui.states import BotStates

from datetime import datetime, date


def show_screen_4_input_phone_number(
    chat_id: int, message_thread_id: int, state: StateContext
):
    output_text = "Ваша Дата рождения успешно сохранена.\n\nВведите Ваш номер телефона в формате 89991234567"

    state.set(BotStates.screen_4_input_phone_number)

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


def show_error(chat_id: int, message_thread_id: int):
    output_text = "Ошибка. Дата рождения должна быть в формате ДД.ММ.ГГГГ от 01.01.1910 до 31.12.2007. Пожалуйста введите Дату рождения ещё раз."

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


def is_correct_date(birth_date: str) -> bool:
    if len(birth_date) != 10:
        return False

    try:
        # strptime проверяет и календарь, поэтому 31.02.2000 вызовет ошибку.
        parsed_date = datetime.strptime(birth_date, "%d.%m.%Y").date()
        min_date = date(1910, 1, 1)
        max_date = date(2007, 12, 31)

        return min_date <= parsed_date <= max_date
    except:
        return False


@bot.message_handler(state=BotStates.screen_3_input_birth_date, content_types=["text"])
def process_screen_3_input_birth_date(message: types.Message, state: StateContext):
    chat_id = message.chat.id
    message_thread_id = message.message_thread_id

    birth_date = message.text.strip()

    if is_correct_date(birth_date) == False:
        # Состояние остаётся прежним, поэтому следующий ответ проверим снова.
        show_error(chat_id, message_thread_id)
        return

    state.add_data(birth_date=birth_date)

    show_screen_4_input_phone_number(chat_id, message_thread_id, state)
