"""
Модуль управления историей сообщений чата.

Предоставляет методы для чтения истории из базы данных и сохранения
новых сообщений в формате, совместимом с LangChain.

:class History: Класс для работы с историей сообщений.
"""

from langchain_core.messages import HumanMessage, AIMessage, BaseMessage

from db.database import SessionLocal
from db.models import Message


class History:
    """
    Класс для чтения и сохранения истории сообщений чата.

    Обеспечивает взаимодействие между базой данных SQLite и форматом
    сообщений LangChain (:class:`HumanMessage` / :class:`AIMessage`).
    """

    @staticmethod
    def get_history_ai(session_id: int) -> list[BaseMessage]:
        """
        Возвращает историю сообщений сессии в формате LangChain.

        Загружает все сообщения указанной сессии из базы данных,
        отсортированные по времени создания, и преобразует их
        в объекты :class:`HumanMessage` или :class:`AIMessage`.

        :param session_id: Идентификатор сессии, историю которой нужно получить.
        :type session_id: int
        :return: Список сообщений в формате LangChain, упорядоченных по времени.
        :rtype: list[BaseMessage]
        """
        history: list[Message] = (
            SessionLocal()
            .query(Message)
            .filter(Message.session_id == session_id)
            .order_by(Message.created_at.asc())
            .all()
        )

        langchain_history: list[BaseMessage] = []

        for message in history:
            if message.role == "user":
                langchain_history.append(HumanMessage(content=message.content))
            elif message.role == "assistant":
                langchain_history.append(AIMessage(content=message.content))

        return langchain_history

    @staticmethod
    def create_message(session_id: int, role: str, content: str) -> None:
        """
        Сохраняет новое сообщение в базе данных.

        Создаёт запись :class:`Message` с указанными параметрами,
        добавляет её в сессию и фиксирует транзакцию.

        :param session_id: Идентификатор сессии, к которой относится сообщение.
        :type session_id: int
        :param role: Роль отправителя (``"user"`` или ``"assistant"``).
        :type role: str
        :param content: Текстовое содержимое сообщения.
        :type content: str
        :return: None
        """
        db = SessionLocal()
        db_message = Message(session_id=session_id, role=role, content=content)
        db.add(db_message)
        db.commit()
        db.close()