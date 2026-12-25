from telebot import custom_filters
from telebot.states.sync.middleware import StateMiddleware

from bot_instance import bot

# При импорте модуль регистрирует обработчик /start.
# Декораторы срабатывают при импорте. Экраны 3 и 4 пока не подключены.
from ui import command_start_handler
from ui import screen_1_register_offer_handler
from ui import screen_2_input_full_name_handler
from ui import screen_3_input_birth_date_handler
from ui import screen_4_input_phone_number_handler
from ui import screen_5_check_register_data_handler

# Фильтр проверяет текущее состояние, middleware передаёт его в обработчики.
bot.add_custom_filter(custom_filters.StateFilter(bot))
bot.setup_middleware(StateMiddleware(bot))

print("NeSber запущен")
# Бот постоянно запрашивает у Telegram новые сообщения и нажатия кнопок.
bot.infinity_polling()
