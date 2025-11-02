import requests
from telebot import TeleBot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

from smart_handbook.api_clients.wikipedia_client import WikipediaClient
from telegram_bot.state import *

# Создаём экземпляр клиента Wikipedia
wikipedia_client = WikipediaClient()

MAX_LEN = 3900  # лимит Telegram ~4096



def _cut(text: str | None) -> str:
    """Обрезает текст до MAX_LEN символов."""
    if not text:
        return ""
    return text if len(text) <= MAX_LEN else text[:MAX_LEN] + "…"


def _keyboard(state: dict) -> InlineKeyboardMarkup:
    """Создает клавиатуру с инлайн-кнопками."""
    # TODO:
    # 1. Создай объект клавиатуры
    # 2. Определи текст кнопки переключения
    # 3. Создай кнопку переключения:
    # 4. Если есть URL статьи, создай кнопку ссылки
    # 5. Верни markup
    try:
        try:
            state['type']
        except:
            print('staaate', state)
        if state['type'] == 'summary':
            state = {'type': 'pass', 'Подробнее': ['wiki_more_info'],
                     'Читать в Wikipedia.': ['wiki_send_link', state["link"]]}
        elif state['type'] == 'full':
            state = {'type': 'pass', 'Кратко': ['wiki_less_info'],
                     'Читать в Wikipedia.': ['wiki_send_link', state["link"]]}
        elif state['type'] == 'pass':
            pass
    except:
        print(state)
    markup = InlineKeyboardMarkup()
    for text in state:
        data = state[text]
        if len(data) == 1 and state[text] != 'pass':
            markup.add(InlineKeyboardButton(text, callback_data=data[0]))
        else:
            if state[text] == 'pass':
                pass
            else:
                markup.add(InlineKeyboardButton(text, callback_data=data[0], url=data[1]))
    return markup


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
        bot.send_message(message.chat.id,"Привет! Я Умный Справочник. Чтобы получить определение, используйте команду /wiki <термин>. Например: /wiki Интеграл")
        get_user_state(message.chat.id)
        update_user_state(message.chat.id,last_message_id = message.message_id)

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
        bot.send_message(message.chat.id,
                         "Я могу найти краткое определение по любому термину из Wikipedia. Просто используйте /wiki <термин>. Пример: /wiki Эйлер")
        update_user_state(message.chat.id, last_message_id=message.message_id)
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
                link = wikipedia_client.get_article_url(term, lang="ru")
                if get_user_state(message.chat.id)['display_mode'] == 'summary':
                    bot.send_message(message.chat.id, answer, reply_markup=_keyboard({'type': 'summary', "link": link}))
                else:
                    bot.send_message(message.chat.id, answer, reply_markup=_keyboard({'type': 'full', "link": link}))
                update_user_state(message.chat.id, last_term=term, display_mode='summary', summary_text=answer,
                          article_url=link, last_message_id=message.message_id)

    @bot.message_handler(func=lambda message: message.text.startswith('/'))
    def unknown_command(message):
        """
        Обработчик неизвестных команд (любая команда, начинающаяся с /).

        TODO:
            Отправь сообщение: "Неизвестная команда. Используйте /wiki <термин>."
        """
        bot.send_message(message.chat.id, "Неизвестная команда. Используйте /wiki <термин>.")
        update_user_state(message.chat.id, last_message_id=message.message_id)