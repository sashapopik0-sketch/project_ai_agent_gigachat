"""
Модуль настройки инструмента веб-поиска и привязки инструментов к LLM.

Инициализирует инструмент поиска Tavily и предоставляет метод
для получения языковой модели с уже привязанными инструментами.

:class Search: Класс-контейнер для инструментов поиска и привязки к LLM.
"""

import os
from typing import Any

from dotenv import load_dotenv
from langchain_tavily import TavilySearch

from .giga_chat import GigaChatLLM

load_dotenv()


class Search:
    """
    Класс для управления инструментами поиска и привязки их к языковой модели.

    Инициализирует инструмент поиска Tavily на уровне класса
    и предоставляет метод для получения LLM с привязанными инструментами.

    :cvar tools: Список доступных инструментов поиска.
    :vartype tools: list[TavilySearch]
    """

    __search_tool: TavilySearch = TavilySearch(
        api_key=os.getenv("TAVILY_API_KEY"),
        max_results=5,
    )
    tools: list[TavilySearch] = [__search_tool]

    @classmethod
    def get_tools(cls) -> Any:
        """
        Возвращает языковую модель с привязанными инструментами поиска.

        Получает экземпляр GigaChat и привязывает к нему список инструментов
        через метод :meth:`bind_tools`, после чего возвращает готовую к вызову модель.

        :return: Языковая модель GigaChat с привязанными инструментами.
        :rtype: Any
        """
        llm = GigaChatLLM.llm_giga_chat
        return llm.bind_tools(cls.tools)