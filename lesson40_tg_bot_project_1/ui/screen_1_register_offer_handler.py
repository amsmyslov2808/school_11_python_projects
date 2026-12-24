from bot_instance import bot

from telebot import types
from telebot.states.sync.context import StateContext

from ui.states import BotStates


def show_screen_2_input_full_name(
    chat_id: int, message_thread_id: int, state: StateContext
):
    output_text = "Введите своё ФИО"

    state.set(BotStates.screen_2_input_full_name)

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


@bot.callback_query_handler(state=BotStates.screen_1_register_offer)
def process_state_screen_1_register_offer(
    call: types.CallbackQuery, state: StateContext
):
    chat_id = call.message.chat.id
    message_thread_id = call.message.message_thread_id

    # Подтверждаем нажатие, чтобы Telegram убрал индикатор загрузки.
    bot.answer_callback_query(call.id)

    # Очищаем состояние и данные предыдущего диалога перед вводом ФИО.
    state.delete()

    show_screen_2_input_full_name(chat_id, message_thread_id, state)
