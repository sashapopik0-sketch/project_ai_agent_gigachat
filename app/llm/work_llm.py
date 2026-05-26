"""
Модуль узлов графа для взаимодействия с языковой моделью.

Содержит класс :class:`WorkLLM` со статическими методами,
используемыми в качестве узлов и условных рёбер графа LangGraph.

:class WorkLLM: Класс с логикой вызова LLM и маршрутизации.
"""

from typing import Union

from langgraph.graph import END

from llm.search import Search
from llm.state import State


class WorkLLM:
    """
    Класс с узлами графа LangGraph для работы с языковой моделью.

    Содержит статические методы для вызова LLM и маршрутизации
    выполнения графа в зависимости от ответа модели.
    """

    @staticmethod
    def call_llm(state: State) -> dict[str, list]:
        """
        Узел графа: вызывает языковую модель с текущим состоянием.

        Получает LLM с привязанными инструментами и передаёт ей
        текущий список сообщений из состояния графа.

        :param state: Текущее состояние графа, содержащее историю сообщений.
        :type state: State
        :return: Словарь с ключом ``"messages"``, содержащий ответ модели.
        :rtype: dict[str, list]
        """
        llm_with_tools = Search.get_tools()
        response = llm_with_tools.invoke(state["messages"])
        return {"messages": [response]}

    @staticmethod
    def route(state: State) -> Union[str, type]:
        """
        Условное ребро графа: определяет следующий узел после вызова LLM.

        Проверяет последнее сообщение в состоянии: если модель вернула
        вызовы инструментов (``tool_calls``), управление передаётся
        узлу ``"tools"``, иначе граф завершает работу.

        :param state: Текущее состояние графа, содержащее историю сообщений.
        :type state: State
        :return: Строка ``"tools"`` для перехода к узлу инструментов,
            либо :data:`END` для завершения графа.
        :rtype: Union[str, type]
        """
        last_message = state["messages"][-1]

        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"
        return END