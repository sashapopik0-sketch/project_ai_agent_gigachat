"""
Модуль сборки и запуска графа LangGraph.

Конфигурирует граф агента: добавляет узлы, рёбра и условные переходы,
компилирует граф и предоставляет метод для получения ответа от LLM.

:class Builder: Класс-контейнер для скомпилированного графа и метода вызова.
"""

from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode

from llm.history import History
from llm.search import Search
from llm.state import State
from llm.work_llm import WorkLLM


class Builder:
    """
    Класс для сборки, компиляции и запуска графа LangGraph.

    Граф включает два узла:

    * ``llm`` — вызов языковой модели (:meth:`WorkLLM.call_llm`);
    * ``search`` — выполнение инструментов поиска (:class:`ToolNode`).

    После вызова LLM граф маршрутизируется через :meth:`WorkLLM.route`:
    при наличии ``tool_calls`` управление передаётся в ``search``,
    иначе граф завершается.

    :cvar graph: Скомпилированный граф LangGraph, готовый к вызову.
    :vartype graph: CompiledGraph
    """

    __tool_node: ToolNode = ToolNode(Search.tools)
    __builder: StateGraph = StateGraph(State)

    __builder.add_node("llm", WorkLLM.call_llm)
    __builder.add_node("search", __tool_node)

    __builder.add_edge(START, "llm")
    __builder.add_conditional_edges(
        "llm", WorkLLM.route, {"tools": "search", END: END}
    )
    __builder.add_edge("search", "llm")

    graph = __builder.compile()

    @classmethod
    def response_llm(cls) -> str:
        """
        Запускает граф и возвращает текстовый ответ языковой модели.

        Загружает историю сессии с ``session_id=1``, передаёт её в граф,
        извлекает последнее сообщение и сохраняет его в базу данных.

        :return: Текстовый ответ языковой модели.
        :rtype: str
        """
        history = History.get_history_ai(1)
        state = cls.graph.invoke(
            {"messages": history}, {"configurable": {"thread_id": "1"}}
        )
        response: str = state["messages"][-1].content
        History.create_message(1, "assistant", response)
        return response