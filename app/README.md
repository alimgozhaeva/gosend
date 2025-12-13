GoSend Backend

Backend-часть сервиса доставки GoSend, реализованная в виде REST API.
Проект предоставляет API для управления пользователями, ресторанами, заказами и доставкой.

 Описание проекта
GoSend — это учебный backend-проект сервиса доставки еды.
Backend реализует:
регистрацию и авторизацию пользователей
работу с ресторанами
создание и отслеживание заказов
изменение статусов заказов
взаимодействие с базой данных PostgreSQL
запуск в Docker-окружении
Проект реализован с использованием FastAPI и соответствует REST-подходу.

    Используемые технологии
Python 3.11
FastAPI
SQLAlchemy
PostgreSQL
Pydantic
Docker
Docker Compose
Swagger (OpenAPI)

    Структура проекта
gosend-backend/
│
├── app/
│   ├── api/            # API роутеры (auth, orders, restaurants, delivery)
│   ├── models/         # SQLAlchemy модели
│   ├── schemas/        # Pydantic схемы
│   ├── db.py           # Подключение к БД
│   ├── main.py         # Точка входа FastAPI
│   └── seed_data.py    # Начальные данные
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

    Запуск проекта
1️ Запуск через Docker (рекомендуется)
docker-compose up --build

После запуска:
Backend доступен по адресу:
http://localhost:8000

Swagger UI:
http://localhost:8000/docs

    API Документация (Swagger)
Swagger автоматически доступен по адресу:
http://localhost:8000/docs


Через Swagger можно:
тестировать все эндпоинты
создавать заказы
получать список заказов
менять статус заказа

    Основные эндпоинты
Проверка работы API
GET /auth/ping
GET /orders/ping
GET /delivery/ping

    Рестораны
GET /restaurants
POST /restaurants

    Заказы
GET /orders
POST /orders
GET /orders/{order_id}
PATCH /orders/{order_id}/status

    Быстрое тестирование через curl

Примеры ручного интеграционного тестирования:
curl http://localhost:8000/orders/ping
curl http://localhost:8000/orders
curl -X POST http://localhost:8000/orders \
  -H "Content-Type: application/json" \
  -d "{\"user_id\":1,\"restaurant_id\":1,\"address\":\"Almaty, Abay 10\"}"

    База данных
Используется PostgreSQL.
Все таблицы создаются автоматически при старте приложения.
    Также реализован seed — начальные данные для:
пользователей
ресторанов
заказов
 
    Docker
Проект полностью контейнеризирован:
отдельный контейнер для backend
отдельный контейнер для PostgreSQL
управление через docker-compose

 - Реализованные требования
REST API
CRUD для заказов
Статусы заказов
Работа с БД
Docker / Docker Compose
Swagger документация
Начальные данные (seed)
Интеграционное тестирование (curl)

- Нереализовано
Веб-интерфейс (frontend) — необязательная часть задания

Вывод
В рамках проекта был разработан backend сервиса доставки GoSend.
Реализованы все основные функции, обеспечена работа с базой данных и контейнеризация приложения.
Проект готов к использованию и демонстрации.