# Payment Visualizer

Тестовое задание для разработчика на Python.

Проект реализован на Django с использованием PostgreSQL.  
Приложение отображает график зависимости величины платежа от даты поступления платежа.  
Также на странице есть кнопка для переключения на гистограмму, показывающую величины платежей и имена плательщиков.

## Используемые технологии

- Python
- Django
- PostgreSQL
- Matplotlib
- python-decouple

## Установка и запуск

Клонировать репозиторий:

```bash
git clone https://github.com/your-username/payment-visualizer.git
cd payment-visualizer
```

Создать виртуальное окружение:

```bash
python -m venv venv
```

Активировать виртуальное окружение на Windows:

```bash
venv\Scripts\activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Создать файл `.env` на основе `.env.example`.

Пример содержимого `.env`:

```env
SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=payment_visualizer
DB_USER=postgres
DB_PASSWORD=your-postgres-password
DB_HOST=localhost
DB_PORT=5432
```

Создать базу данных PostgreSQL:

```sql
CREATE DATABASE payment_visualizer;
```

Применить миграции:

```bash
python manage.py migrate
```

Загрузить тестовые данные:

```bash
python manage.py load_test_data
```

Создать администратора:

```bash
python manage.py createsuperuser
```

Запустить сервер:

```bash
python manage.py runserver
```

Открыть приложение:

```text
http://127.0.0.1:8000/
```

Админ-панель:

```text
http://127.0.0.1:8000/admin/
```

## Структура данных

В базе данных используются две основные таблицы:

- `Payer` — информация о плательщиках;
- `Payment` — информация о платежах.

Таблица `Payment` содержит сумму платежа, процент, дату платежа и ссылку на плательщика.

## Визуализация

На главной странице отображается график зависимости суммы платежа от даты поступления платежа.

Кнопка на странице переключает график на гистограмму, где отображаются суммы платежей по плательщикам.

## Безопасность

Настоящие данные окружения хранятся в файле `.env`.

Файл `.env` не добавляется в репозиторий, так как он указан в `.gitignore`.

В репозиторий добавляется только `.env.example`, чтобы показать пример необходимых переменных окружения.