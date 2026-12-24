from bot_instance import bot

from telebot import types
from telebot.states.sync.context import StateContext

from ui.states import BotStates


def show_screen_3_input_birth_date(
    chat_id: int, message_thread_id: int, state: StateContext
):
    output_text = (
        "Ваше ФИО успешно сохранено.\n\nВведите дату рождения в формате ДД.ММ.ГГГГ"
    )

    state.set(BotStates.screen_3_input_birth_date)

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


def show_error(chat_id: int, message_thread_id: int):
    output_text = "Ошибка. Длина ФИО должна быть от 2 до 30 символов. Пожалуйста введите ФИО ещё раз."

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


@bot.message_handler(state=BotStates.screen_2_input_full_name, content_types=["text"])
def process_screen_2_input_full_name(message: types.Message, state: StateContext):
    chat_id = message.chat.id
    message_thread_id = message.message_thread_id

    full_name = message.text.strip()

    if len(full_name) < 2 or len(full_name) > 30:
        # Состояние остаётся прежним, поэтому следующий ответ проверим снова.
        show_error(chat_id, message_thread_id)
        return

    # ФИО пока хранится в памяти диалога. Следующие шаги дополнят анкету.
    state.add_data(full_name=full_name)

    show_screen_3_input_birth_date(chat_id, message_thread_id, state)
