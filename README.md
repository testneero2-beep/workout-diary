# Дневник тренировок

Веб-приложение для записи тренировок в зале. Пользователь ведёт справочник
упражнений, создаёт тренировки и записывает в них подходы: какое упражнение,
какой вес и сколько повторений. Все записи можно посмотреть на одной странице.

Подробное описание и план работ: [Техническое задание](Техническое%20задание.md)

## Стек технологий

- Python 3.12
- Django 5.2
- Django REST Framework
- SQLite
- HTML-шаблоны Django
- Тесты: встроенный `unittest` Django + `APITestCase` из DRF

## Команда

| ФИО | Группа | GitHub |
|-----|--------|--------|
| Росликов Владимир Андреевич | ЭУ-112 | [@testneero2-beep](https://github.com/testneero2-beep) |
| Первушин Егор Евгеньевич | ЭУ-112 | [@mostotank-design](https://github.com/mostotank-design) |

## Запуск проекта

Нужен Python 3.12 или новее.

```bash
git clone https://github.com/testneero2-beep/workout-diary.git
cd workout-diary

python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

После запуска сайт будет доступен по адресу http://127.0.0.1:8000/.

Чтобы не заполнять базу вручную, можно добавить тестовые упражнения и тренировки:

```bash
python manage.py fill_demo
```

С флагом `--clear` старые данные сначала удаляются.
