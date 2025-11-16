# Tunejdec - Обмен валют

Приложение для обмена валют на базе FastAPI, упакованное в Docker.

## Функционал

- Просмотр курсов валют (USD, EUR, RUB)
- Конвертер валют
- Работает в Docker (изолированно)

## Структура проекта

```
FastAPI1/
├── main.py              # FastAPI приложение
├── requirements.txt     # Зависимости
├── Dockerfile          # Docker инструкции
├── .dockerignore      # Исключения для Docker
├── templates/         # HTML шаблоны
│   ├── index.html     # Страница с курсами
│   └── converter.html # Конвертер валют
└── README.md          # Документация
```

## Запуск в Docker

### 1. Сборка образа

```bash
cd C:\Users\Andrei2\PycharmProjects\FastAPI1
docker build -t tunejdec .
```

### 2. Запуск контейнера

```bash
docker run -d -p 8000:8000 --name tunejdec-container tunejdec
```

### 3. Открыть в браузере

- http://localhost:8000 - Главная страница (курсы валют)
- http://localhost:8000/converter - Конвертер валют
- http://localhost:8000/docs - Документация API (Swagger)
- http://localhost:8000/health - Проверка здоровья

### 4. Остановка контейнера

```bash
docker stop tunejdec-container
docker rm tunejdec-container
```

## API Endpoints

- `GET /` - Главная страница с курсами
- `GET /converter` - Страница конвертера
- `POST /convert` - Конвертация валют
- `GET /api/rates` - JSON API для получения курсов
- `GET /health` - Проверка здоровья сервиса

## Технологии

- FastAPI - веб-фреймворк
- Jinja2 - шаблонизатор HTML
- Docker - контейнеризация
- Uvicorn - ASGI сервер

## Автор

Zienkovich Andrei

