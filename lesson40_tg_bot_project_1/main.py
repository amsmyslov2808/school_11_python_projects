from telebot import custom_filters
from telebot.states.sync.middleware import StateMiddleware

from bot_instance import bot

# При импорте модуль регистрирует обработчик /start.
from ui import command_start_handler
from ui import screen_1_register_offer_handler
from ui import screen_2_input_full_name_handler

# Фильтр проверяет текущее состояние, middleware передаёт его в обработчики.
bot.add_custom_filter(custom_filters.StateFilter(bot))
bot.setup_middleware(StateMiddleware(bot))

print("NeSber запущен")
bot.infinity_polling()
