"""
Модуль определения моделей базы данных для истории чата.

Содержит декларативные модели SQLAlchemy, описывающие структуру таблиц
в базе данных хранения сообщений чата.

:models:
    Message — модель сообщения чата, привязанная к таблице "messages".
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import Mapped
from sqlalchemy.sql import func

from db.database import Base  # type: ignore[import-not-found]


class Message(Base):  # type: ignore[misc]
    """
    Модель сообщения чата, хранящегося в базе данных.

    Соответствует таблице ``messages`` и представляет одно сообщение
    в рамках сессии диалога.

    :ivar id: Уникальный идентификатор сообщения (первичный ключ).
    :vartype id: int
    :ivar session_id: Идентификатор сессии, к которой принадлежит сообщение.
    :vartype session_id: Optional[int]
    :ivar role: Роль отправителя сообщения (например, "user" или "assistant").
    :vartype role: str
    :ivar content: Текстовое содержимое сообщения.
    :vartype content: str
    :ivar created_at: Временная метка создания сообщения (с учётом часового пояса).
    :vartype created_at: Optional[datetime]
    """

    __tablename__ = "messages"

    id: Mapped[int] = Column(Integer, primary_key=True, index=True)
    session_id: Mapped[Optional[int]] = Column(Integer)
    role: Mapped[str] = Column(String, nullable=False)
    content: Mapped[str] = Column(Text, nullable=False)
    created_at: Mapped[Optional[datetime]] = Column(
        DateTime(timezone=True),
        server_default=func.now()  # pylint: disable=E1102
    )