from bot_instance import bot

from telebot import types
from telebot.states.sync.context import StateContext

from ui.states import BotStates


def show_screen_5_check_register_data(
    chat_id: int, message_thread_id: int, state: StateContext
):
    full_name = ""
    birth_date = ""
    phone_number = ""

    with state.data() as data:
        full_name = data["full_name"]
        birth_date = data["birth_date"]
        phone_number = data["phone_number"]

    output_text = (
        f"Проверьте правильность введённых данных\n\n"
        f"ФИО: {full_name}\n"
        f"Дата рождения: {birth_date}\n"
        f"Номер телефона: {phone_number}\n"
    )

    inline_keyboard = types.InlineKeyboardMarkup()

    inline_keyboard.add(
        types.InlineKeyboardButton("Подтверждаю", callback_data="accepted")
    )

    inline_keyboard.add(
        types.InlineKeyboardButton("Ошибка ввода", callback_data="error")
    )

    state.set(BotStates.screen_5_check_register_data)

    bot.send_message(
        chat_id,
        output_text,
        message_thread_id=message_thread_id,
        reply_markup=inline_keyboard,
    )


def show_error(chat_id: int, message_thread_id: int):
    output_text = "Ошибка. Номер телефона должен быть в формате 89991234567. Пожалуйста введите Номер телефона ещё раз."

    bot.send_message(chat_id, output_text, message_thread_id=message_thread_id)


def is_correct_phone_number(phone_number: str) -> bool:
    if len(phone_number) != 11:
        return False

    if phone_number.startswith("89") == False:
        return False

    if phone_number.isdigit() == False:
        return False

    return True


@bot.message_handler(
    state=BotStates.screen_4_input_phone_number, content_types=["text"]
)
def process_screen_4_input_phone_number(message: types.Message, state: StateContext):
    chat_id = message.chat.id
    message_thread_id = message.message_thread_id

    phone_number = message.text.strip()

    if is_correct_phone_number(phone_number) == False:
        # Состояние остаётся прежним, поэтому следующий ответ проверим снова.
        show_error(chat_id, message_thread_id)
        return

    state.add_data(phone_number=phone_number)

    show_screen_5_check_register_data(chat_id, message_thread_id, state)
