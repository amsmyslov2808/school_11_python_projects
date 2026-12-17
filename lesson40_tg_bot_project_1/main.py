from telebot import custom_filters
from telebot.states.sync.middleware import StateMiddleware

from bot_instance import bot

from ui import command_start_handler

bot.add_custom_filter(custom_filters.StateFilter(bot))
bot.setup_middleware(StateMiddleware(bot))

print("NeSber запущен")
bot.infinity_polling()
