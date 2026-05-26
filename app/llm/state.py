"""
Модуль определения состояния графа LangGraph.

Содержит типизированный словарь ``State``, используемый как схема
состояния при работе с графом агента.

:data State: Типизированный словарь, представляющий состояние графа.
"""

from typing import Annotated

from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
from typing_extensions import TypedDict


class State(TypedDict):
    """
    Схема состояния графа LangGraph.

    Используется для передачи данных между узлами графа.
    Поле ``messages`` автоматически объединяет новые сообщения
    с уже существующими благодаря редьюсеру :func:`add_messages`.

    :ivar messages: Список сообщений диалога. При обновлении состояния
        новые сообщения добавляются к существующим, а не заменяют их.
    :vartype messages: list[BaseMessage]
    """

    messages: Annotated[list[BaseMessage], add_messages]