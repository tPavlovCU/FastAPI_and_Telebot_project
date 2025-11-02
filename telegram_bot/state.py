# Словарь для хранения состояний пользователей
# Структура: {chat_id: {...state...}}
user_states = {}


def get_user_state(chat_id: int) -> dict:
    """
    Получает состояние пользователя. Создает новое, если не существует.

    Args:
        chat_id (int): ID чата пользователя

    Returns:
        dict: Словарь с состоянием пользователя
    """
    # TODO:
    # 1. Если chat_id нет в user_states, создай новое состояние:
    #    {
    #        'last_term': None,
    #        'display_mode': 'summary',  # или 'full'
    #        'summary_text': None,
    #        'full_text': None,
    #        'article_url': None,
    #        'last_message_id': None
    #    }
    # 2. Верни user_states[chat_id]
    try:
        return user_states[chat_id]
    except:
        user_states[chat_id] = {
            'last_term': None,
            'display_mode': 'summary',  # или 'full'
            'summary_text': None,
            'full_text': None,
            'article_url': None,
            'last_message_id': None
        }

    return user_states[chat_id]
def update_user_state(chat_id: int, **kwargs) -> None:
    """
    Обновляет состояние пользователя.

    Args:
        chat_id (int): ID чата пользователя
        **kwargs: Параметры для обновления
    """
    # TODO:
    # 1. Получи состояние
    # 2. Обнови его
    if chat_id not in user_states:
        get_user_state(chat_id)
    for key, value in kwargs.items():
        if key not in user_states[chat_id]:
            print('Ошибка ключа', key, value[:15], user_states[chat_id])

        user_states[chat_id][key] = value
    return None


def clear_user_state(chat_id: int) -> None:
    """
    Очищает состояние пользователя.

    Args:
        chat_id (int): ID чата пользователя
    """
    # TODO:
    # Удали chat_id из user_states, если он там есть
    del user_states[chat_id]
    return None