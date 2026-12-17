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
    pass


@bot.message_handler(commands=["start"])
def process_command_start(message: types.Message, state: StateContext):
    chat_id = message.chat.id
    message_thread_id = message.message_thread_id

    user = command_start_services.find_user_by_chat_id(chat_id)

    if user == None:
        show_screen_1_register_offer(chat_id, message_thread_id, state)
    else:
        show_screen_6_show_main_menu(chat_id, message_thread_id, state, user)
