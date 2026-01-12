from telebot.types import ReplyKeyboardMarkup, KeyboardButton

def phone_button():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("📱 Отправить номер", request_contact=True))
    return kb