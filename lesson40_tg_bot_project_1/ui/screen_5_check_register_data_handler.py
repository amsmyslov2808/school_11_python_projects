from bot_instance import bot

from telebot import types
from telebot.states.sync.context import StateContext

from ui.states import BotStates

import services.screen_5_check_register_data_service as service_layer


def show_accepted(chat_id: int, message_thread_id: int, state: StateContext):
    output_text = (
        "Данные успено сохранены\n" "Вернитесь в главное меню нажав или введя /start"
    )

    state.set(BotStates.the_end_of_process)

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


def show_error(chat_id: int, message_thread_id: int, state: StateContext):
    output_text = (
        "Сохранение отменено\n" "Вернитесь в начало регистрации нажав или введя /start"
    )

    state.set(BotStates.the_end_of_process)

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


@bot.callback_query_handler(state=BotStates.screen_5_check_register_data)
def process_screen_5_check_register_data(
    call: types.CallbackQuery, state: StateContext
):
    chat_id = call.message.chat.id
    message_thread_id = call.message.message_thread_id

    callback_data = call.data

    # Подтверждаем нажатие, чтобы Telegram убрал индикатор загрузки.
    bot.answer_callback_query(call.id)

    if callback_data == "accepted":

        full_name = ""
        birth_date = ""
        phone_number = ""

        with state.data() as data:
            full_name = data["full_name"]
            birth_date = data["birth_date"]
            phone_number = data["phone_number"]

        service_layer.register_user(chat_id, full_name, birth_date, phone_number)

        state.delete()

        show_accepted(chat_id, message_thread_id, state)
    elif callback_data == "error":

        state.delete()

        show_error(chat_id, message_thread_id, state)
