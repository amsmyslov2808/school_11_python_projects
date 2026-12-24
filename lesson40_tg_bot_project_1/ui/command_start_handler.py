from bot_instance import bot

from telebot import types
from telebot.states.sync.context import StateContext

import services.command_start_services as command_start_services

from model.entities.user import User

from ui.states import BotStates


def show_screen_1_register_offer(
    chat_id: int, message_thread_id: int, state: StateContext
):
    output_text = "Добро пожаловать в Банк NeSber!\n\nДля начала работы, пожалуйста, зарегистрируйтесь в системе."

    # При нажатии Telegram пришлёт значение callback_data в поле call.data.
    inline_keyboard = types.InlineKeyboardMarkup()

    inline_keyboard.add(
        types.InlineKeyboardButton("Зарегистрироваться", callback_data="register")
    )

    state.set(BotStates.screen_1_register_offer)

    bot.send_message(
        chat_id,
        output_text,
        message_thread_id=message_thread_id,
        reply_markup=inline_keyboard,
    )


def show_screen_6_show_main_menu(
    chat_id: int, message_thread_id: int, state: StateContext, user: User
):
    full_name = user.full_name
    total_money = command_start_services.get_total_money_for_user(user.id)

    output_text = f"{full_name}, Добро пожаловать в Банк NeSber!\n\nОбщий баланс на ваших картах: {total_money} руб."

    inline_keyboard = types.InlineKeyboardMarkup()

    inline_keyboard.add(types.InlineKeyboardButton("Карты", callback_data="cards"))

    inline_keyboard.add(
        types.InlineKeyboardButton(
            "История операций", callback_data="operations_history"
        )
    )

    inline_keyboard.add(
        types.InlineKeyboardButton("Персональные данные", callback_data="user_data")
    )

    # Данные пользователя будут доступны следующим обработчикам.
    state.add_data(user=user)
    state.set(BotStates.screen_6_show_main_menu)

    bot.send_message(
        chat_id,
        output_text,
        message_thread_id=message_thread_id,
        reply_markup=inline_keyboard,
    )


@bot.message_handler(commands=["start"])
def process_command_start(message: types.Message, state: StateContext):
    chat_id = message.chat.id
    # В группе с темами этот ID позволяет ответить в той же теме.
    message_thread_id = message.message_thread_id

    # Новый чат получает приглашение к регистрации, знакомый — главное меню.
    user = command_start_services.find_user_by_chat_id(chat_id)

    if user == None:
        show_screen_1_register_offer(chat_id, message_thread_id, state)
    else:
        show_screen_6_show_main_menu(chat_id, message_thread_id, state, user)
