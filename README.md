# Telegram VPN Bot (aiogram 3 + Xray/VLESS)

Production-oriented scaffold бота для продажи и управления VPN доступом через x-ui/3x-ui.

## Структура

- `bot/handlers` — пользовательские, админские и платежные обработчики
- `bot/services` — x-ui API, платежная логика, генерация конфигов, REST API
- `bot/database`, `bot/models` — async SQLAlchemy и модели
- `bot/middlewares` — rate limit / auth
- `bot/utils` — логирование, шифрование
- `migrations/schema.sql` — SQL-схема
- `docker-compose.yml` — bot + api + postgres + redis

## Запуск

```bash
cp .env.example .env
docker compose up --build
```

Локально:
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m bot.app
```

## Ключевые возможности

- Регистрация через Telegram ID (`/start`)
- Личный кабинет (статус/срок)
- Тарифы: 7/30/90/безлимит (см. `TARIFFS`)
- Генерация VLESS link + QR + выдача файлом
- Поддержка нескольких inbound-серверов x-ui
- Заготовка под Telegram payment webhook
- REST API для внешних сервисов (`/users/{telegram_id}`)
- Redis storage для FSM/кэша
- Защита: rate limit, проверка admin id, шифрование sensitive data

## Пример интеграции с x-ui API

`bot/services/xui_client.py`:
- `login()` — авторизация в панели
- `create_client(inbound_id, email)` — создание клиента Xray
- `delete_client(inbound_id, client_uuid)` — удаление клиента Xray

## Webhook

Для Telegram webhook используйте `USE_WEBHOOK=true` и поднимайте reverse proxy с TLS.

## Что расширить до полного production

- Реальные провайдеры оплат: CryptoBot / YooKassa / Stripe / Stars
- Фоновые задачи (APScheduler/Celery) для деактивации истекших подписок
- Полноценные FSM-сценарии покупки, промокодов, referral
- Аудит-логи в отдельную таблицу + Sentry
- Полный CI/CD и Alembic миграции
