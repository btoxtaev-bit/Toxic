import telebot
import database
import buttons

bot = telebot.TeleBot("8537811276:AAFIkIZvKjRQ0GsVn2P1Pbz7Duy37Unv1yI")


@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id

    if database.check_user(user_id):
        bot.send_message(user_id, "Ты уже зарегистрирован ✅")
    else:
        bot.send_message(user_id, "Привет! Как тебя зовут?")
        bot.register_next_step_handler(message, get_name)


def get_name(message):
    name = message.text
    bot.send_message(
        message.chat.id,
        "Теперь отправь номер телефона 👇",
        reply_markup=buttons.phone_button()
    )
    bot.register_next_step_handler(message, get_phone, name)


def get_phone(message, name):
    if not message.contact:
        bot.send_message(
            message.chat.id,
            "Нужно нажать кнопку ⬇️"
        )
        bot.register_next_step_handler(message, get_phone, name)
        return

    phone = message.contact.phone_number
    user_id = message.from_user.id

    database.register_user(user_id, name, phone)

    bot.send_message(
        user_id,
        f"✅ Данные сохранены!\n\n"
        f"Имя: {name}\n"
        f"Телефон: {phone}",
        reply_markup=telebot.types.ReplyKeyboardRemove()
    )


bot.polling(non_stop=True)