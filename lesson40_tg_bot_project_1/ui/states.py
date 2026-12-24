from telebot.states import State, StatesGroup


# Состояния соответствуют шагам регистрации и главному меню.
# Фильтр state выбирает обработчик по тому, какого ответа сейчас ждёт бот.
class BotStates(StatesGroup):
    screen_1_register_offer = State()
    screen_2_input_full_name = State()
    screen_3_input_birth_date = State()
    screen_4_input_phone_number = State()
    screen_5_check_register_data = State()
    screen_6_show_main_menu = State()
    the_end_of_process = State()
