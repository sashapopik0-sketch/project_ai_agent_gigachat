"""
Тесты для модуля :mod:`app.llm.search`.

Проверяет корректность метода :meth:`Search.get_tools`:
убеждается, что LLM вызывается с правильным набором инструментов
и что возвращается результат вызова :meth:`bind_tools`.
"""

from unittest.mock import MagicMock, patch

from app.llm.giga_chat import GigaChatLLM
from app.llm.search import Search


def test_get_tools() -> None:
    """
    Тест метода :meth:`Search.get_tools`.

    Проверяет, что:

    * метод вызывает :meth:`bind_tools` ровно один раз с ожидаемым
    списком инструментов;
    * возвращаемое значение совпадает с результатом :meth:`bind_tools`.

    Использует :func:`unittest.mock.patch.object` для подмены
    :attr:`GigaChatLLM.llm_giga_chat` и :attr:`Search.tools`
    на mock-объекты, изолируя тест от внешних зависимостей.
    """
    expected_tools: list[dict[str, str]] = [
        {"name": "search", "description": "Поиск в интернете"},
        {"name": "calculate", "description": "Математическое вычисление"},
    ]

    mock_llm_instance: MagicMock = MagicMock()
    mock_bound_llm: MagicMock = MagicMock()

    mock_llm_instance.bind_tools.return_value = mock_bound_llm

    with patch.object(GigaChatLLM, "llm_giga_chat", mock_llm_instance):
        with patch.object(Search, "tools", expected_tools):
            result = Search.get_tools()

            mock_llm_instance.bind_tools.assert_called_once_with(expected_tools)
            assert result is mock_bound_llm