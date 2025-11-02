from urllib.parse import quote

import requests
from telebot import types

from smart_handbook.api_clients.wikipedia_client import WikipediaClient
from telegram_bot.handlers.command_handlers import _cut, _keyboard
from telegram_bot.state import get_user_state, update_user_state, clear_user_state

wikipedia_client = WikipediaClient()


def register_callback_handlers(bot):
    """
    Регистрирует обработчики callback-запросов для бота.

    Args:
        bot: Экземпляр telebot.TeleBot
    """

    # @bot.callback_query_handler(func=lambda call: call.data.startswith('wiki:'))
    @bot.callback_query_handler(func=lambda call: True)
    def handle_wiki_callback(call):
        """Обработчик callback-запросов для кнопок Wikipedia."""
        # TODO:
        # 1. Подтверди получение callback
        # 2. Получи данные о сообщении, chat id, id сообщения и состояние пользователя
        # 3. Проверь, что редактируем правильное сообщение
        # 4. Проверь действие
        # 5. Переключи режим
        # 6. Обнови состояние
        # 7. Отредактируй сообщение
        bot.answer_callback_query(call.id)
        message = call.message
        message_id = call.message.id
        chat_id = call.message.chat.id
        link = wikipedia_client.get_article_url(get_user_state(chat_id)['last_term'], lang="ru")
        markup_more = _keyboard(
            state={'type': 'pass', 'Подробнее': ['wiki_more_info'], 'Читать в Wikipedia.': ['wiki_send_link', link]})
        markup_less = _keyboard(
            state={'type': 'pass', 'Кратко': ['wiki_less_info'], 'Читать в Wikipedia.': ['wiki_send_link', link]})
        try:
            last_term = get_user_state(chat_id)['last_term']
        except:
            print('Пользователя нет в state')
        if call.data == 'wiki_more_info':
            answer = wikipedia_client.get_full_article(last_term, lang="ru")
            bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=_cut(answer), reply_markup=markup_less)
            update_user_state(chat_id, display_mode='full', full_text=answer)
        elif call.data == 'wiki_less_info':
            answer = wikipedia_client.get_summary(last_term, lang="ru")
            bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=_cut(answer), reply_markup=markup_more)
            update_user_state(chat_id, display_mode='summary', summary_text=answer)
