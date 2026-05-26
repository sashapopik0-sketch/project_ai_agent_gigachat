"""
Модуль инициализации языковой модели GigaChat.

Загружает учётные данные из переменных окружения и создаёт
единственный экземпляр модели, используемый во всём приложении.

:class GigaChatLLM: Обёртка над клиентом GigaChat.
"""

import os

from dotenv import load_dotenv
from langchain_gigachat import GigaChat

load_dotenv()


class GigaChatLLM:
    """
    Класс-контейнер для экземпляра языковой модели GigaChat.

    Предоставляет единственный экземпляр :class:`GigaChat`, настроенный
    на основе переменных окружения. Экземпляр создаётся на уровне класса
    и повторно используется во всём приложении.

    :cvar llm_giga_chat: Инициализированный клиент GigaChat.
    :vartype llm_giga_chat: GigaChat
    """

    llm_giga_chat: GigaChat = GigaChat(
        credentials=os.getenv("GIGA_CREDENTIALS"),
        verify_ssl_certs=False,
        temperature=0.5,
    )