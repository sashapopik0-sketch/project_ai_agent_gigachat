"""
Конфигурационный модуль pytest (conftest).

Добавляет корневую директорию проекта в :data:`sys.path`,
чтобы тесты могли импортировать пакеты приложения без установки проекта
в окружение через ``pip install -e .``.
"""

import sys
from pathlib import Path

ROOT_DIR: Path = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT_DIR))