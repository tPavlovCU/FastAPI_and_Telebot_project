import requests
from telebot import TeleBot

from smart_handbook.api_clients.wikipedia_client import WikipediaClient

# Создаём экземпляр клиента Wikipedia
wikipedia_client = WikipediaClient()


def register_handlers(bot):
    """
    Регистрирует все обработчики команд для бота.
    
    Args:
        bot: Экземпляр telebot.TeleBot
    
    TODO:
        Реализуй все обработчики команд внутри этой функции.
        Используй декораторы @bot.message_handler() для регистрации.
    """



    @bot.message_handler(commands=['start'])
    def start_command(message):
        """
        Обработчик команды /start.
        
        TODO:
            Отправь приветственное сообщение с помощью bot.send_message()
            Подскажи пользователю, как использовать бота.
            Пример: "Привет! Я Умный Справочник. Чтобы получить определение, 
                     используйте команду /wiki <термин>. Например: /wiki Интеграл"
        """
        bot.send_message(message.chat.id, "Привет! Я Умный Справочник. Чтобы получить определение, используйте команду /wiki <термин>. Например: /wiki Иниеграл")


    
    @bot.message_handler(commands=['help'])
    def help_command(message):
        """
        Обработчик команды /help.
        
        TODO:
            Отправь справку по использованию бота.
            Покажи примеры команд.
            Пример: "Я могу найти краткое определение по любому термину из Wikipedia.
                     Просто используйте команду /wiki <термин>.\nПример: /wiki Эйлер"
        """
        bot.send_message(message.chat.id, "Я могу найти краткое определение по любому термину из Wikipedia. Просто используйте /wiki <термин>. Пример: /wiki Эйлер")
    
    @bot.message_handler(commands=['wiki'])
    def wiki_command(message):
        """
        Обработчик команды /wiki.
        
        TODO:
            1. Извлеки термин
            2. Если термин не указан:
               - Отправь подсказку: "Пожалуйста, укажите термин для поиска..."
            3. Получи термин
            4. Вызови wikipedia_client.get_summary(term, lang="ru") в блоке try/except:
               - Если summary не None -> отправь его пользователю
               - Если summary == None -> отправь "Термин '{term}' не найден в Wikipedia."
            5. Обработай исключения
        """
        term = (message.text.strip('/wiki '))
        if term == '':
            bot.send_message(message.chat.id, 'Пожалуйста, укажите термин для поиска. Пример: /wiki интеграл')
        else:
            try:
                answer = wikipedia_client.get_summary(term, lang="ru")
            except:
                print('Ошибка обращения к get_summary')
            if answer is None:
                bot.send_message(message.chat.id, f'Термин {term} не найден в Wikipedia.')
            else:
                bot.send_message(message.chat.id, answer)
                #try:
                #    bot.send_message(message.chat.id, wikipedia_client.get_article_url(term))
                #except:
                #    print(wikipedia_client.get_article_url(term))
    @bot.message_handler(func=lambda message: message.text.startswith('/'))
    def unknown_command(message):
        """
        Обработчик неизвестных команд (любая команда, начинающаяся с /).

        TODO:
            Отправь сообщение: "Неизвестная команда. Используйте /wiki <термин>."
        """
        bot.send_message(message.chat.id, "Неизвестная команда. Используйте /wiki <термин>.")

    @bot.callback_query_handler(func=lambda call: True)
    def callback_query_handler(call):
        pass
