import telebot
from telebot.storage import StateMemoryStorage

# @ne_sber_bot
bot = telebot.TeleBot(
    token="9070266763:AAGzqC0Fz6aNbUQZddpsNePMTADgZxJ9T8c",
    # Состояния диалогов хранятся в памяти и сбрасываются при перезапуске.
    state_storage=StateMemoryStorage(),
    use_class_middlewares=True,
)
