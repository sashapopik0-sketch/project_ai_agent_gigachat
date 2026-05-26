"""
Модуль конфигурации подключения к базе данных.

Инициализирует движок SQLAlchemy, фабрику сессий и базовый класс
для декларативных моделей. Использует SQLite в качестве хранилища.

:data BASE_DIR: Абсолютный путь к директории, содержащей данный файл.
:data DB_PATH: Абсолютный путь к файлу базы данных SQLite.
:data DATABASE_URL: Строка подключения к базе данных в формате SQLAlchemy.
:data engine: Движок SQLAlchemy для работы с базой данных.
:data SessionLocal: Фабрика сессий SQLAlchemy.
:data Base: Базовый класс для декларативных моделей SQLAlchemy.
"""

from pathlib import Path

from sqlalchemy import create_engine, select
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session

BASE_DIR: Path = Path(__file__).resolve().parent
DB_PATH: Path = BASE_DIR / "chat_history.db"

DATABASE_URL: str = f"sqlite:///{DB_PATH}"

engine: Engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal: sessionmaker[Session] = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """Базовый класс для всех декларативных моделей SQLAlchemy."""