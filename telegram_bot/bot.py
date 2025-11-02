import os
from pathlib import Path

import telebot
from dotenv import load_dotenv

from telegram_bot.handlers.command_handlers import register_handlers
from telegram_bot.handlers.callback_handlers import register_callback_handlers
def main() -> None:
    """
    Запускает бота.
    
    TODO:
        1. Загрузи .env файл
        2. Получи токен из переменной окружения
        3. Проверь, что токен не пустой
        4. Создай экземпляр бота
        5. Зарегистрируй обработчики команд
        6. Выведи сообщение о запуске
        7. Запусти бота
        8. Оберни создание и запуск бота в try/except
    """
    '''
    #try:
        load_dotenv('../token.env')
        TOKEN = os.getenv("TG_BOT_TOKEN")
        if TOKEN is None:
            print('пустой токен')
        else:
            bot = telebot.TeleBot(TOKEN)
            register_handlers(bot)
            try:
                register_callback_handlers(bot)
            except:
                print('callback не зарегистрирован')
            bot.polling(none_stop=True)
        '''

    load_dotenv('../token.env')
    TOKEN = os.getenv("TG_BOT_TOKEN")
    if TOKEN is None:
        print('пустой токен')
    else:
        try:
            bot = telebot.TeleBot(TOKEN)
            register_handlers(bot)
            register_callback_handlers(bot)
            bot.polling(none_stop=True)
        except:
            print('некорректный токен')
    #except Exception as e:
    #    print('произошла ошибка', e)






if __name__ == "__main__":
    main()
