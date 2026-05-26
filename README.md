# Chat Assistant

Чат-ассистент на основе GigaChat с поддержкой веб-поиска через Tavily. Построен на FastAPI, LangGraph и SQLAlchemy.

---

## Стек технологий

- **FastAPI** — веб-сервер
- **LangGraph** — граф агента (LLM + инструменты)
- **GigaChat** — языковая модель от Сбера
- **Tavily** — инструмент веб-поиска
- **SQLAlchemy + SQLite** — хранение истории сообщений

---

## Получение API-ключей

### 1. GigaChat (Сбер)

1. Перейдите на [https://developers.sber.ru](https://developers.sber.ru) и зарегистрируйтесь или войдите в аккаунт.
2. В личном кабинете создайте новый проект и подключите **GigaChat API**.
3. Найдите кнопку `Настроить API`, вы увидите **Client ID** и чуть ниже **Ключ авторизации**, получите и используйте в своем проекте. 

### 2. Tavily ⚠️ Требует VPN

> Сервис Tavily недоступен с российских IP-адресов. Для регистрации необходимо подключение через VPN.

1. Подключитесь к VPN.
2. Перейдите на [https://www.tavily.com](https://www.tavily.com) и создайте аккаунт.
3. В личном кабинете перейдите в раздел **API Keys**.
4. Скопируйте сгенерированный ключ — это значение `TAVILY_API_KEY`.

---

## Установка и запуск

### 1. Клонируйте репозиторий

```bash
git clone <url-репозитория>
cd <папка-проекта>
```

### 2. Создайте виртуальное окружение и установите зависимости

```bash
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
.venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

### 3. Создайте файл `.env`

В корне проекта создайте файл `.env` и заполните его своими ключами:

```env
GIGA_CREDENTIALS=ваш_base64_ключ_gigachat   # или сразу ключ авторизации
TAVILY_API_KEY=ваш_ключ_tavily
```

### 4. Запустите сервер

Перейдите в папку `app` и запустите uvicorn:

```bash
cd app
uvicorn main:app --reload
```

После запуска сервер будет доступен по адресу: [http://127.0.0.1:8000](http://127.0.0.1:8000)

Интерактивная документация API (Swagger): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## Запуск тестов

Из корневой директории проекта:

```bash
pytest -v
```

---

## Структура проекта

```
├── app/
│   ├── main.py              # Точка входа FastAPI
│   ├── db/
│   │   ├── chat_history.db  # После запуска приложения
│   │   ├── database.py      # Подключение к БД
│   │   └── models.py        # Модели SQLAlchemy
│   ├── llm/
│   │   ├── builder.py       # Сборка графа LangGraph
│   │   ├── giga_chat.py     # Инициализация GigaChat
│   │   ├── history.py       # История сообщений
│   │   ├── search.py        # Инструмент поиска Tavily
│   │   ├── state.py         # Схема состояния графа
│   │   └── work_llm.py      # Узлы графа
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │       └── script.js
│   ├── templates/
│       └── index.html
├── test/
│   ├── conftest.py
│   └── test_search.py
├── Dockerfile
├── .env                     
└── requirements.txt
```
