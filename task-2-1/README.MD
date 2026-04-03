# Task 2.1 — API Tests

Автоматические тесты для API `https://qa-internship.avito.com`.

## Структура проекта

```
task-2-1/
├── tests/
│   ├── conftest.py               # Фикстуры pytest
│   ├── test_create_item.py       # POST /api/1/item
│   ├── test_get_item.py          # GET /api/1/item/:id
│   ├── test_get_seller_items.py  # GET /api/1/:sellerID/item
│   ├── test_statistic.py         # GET /api/1/statistic/:id
│   └── test_e2e.py               # E2E-сценарии
├── TESTCASES.md
├── BUGS.md
├── requirements.txt
├── pytest.ini
└── .flake8
```

## Требования

- Python 3.11+
- [Allure CLI](https://allurereport.org/docs/install/) (опционально, для отчётов)

Проверить версию Python:

```bash
python --version
```

## Установка

```bash
# Создать виртуальное окружение
python -m venv venv

# Активировать
source venv/bin/activate     # macOS / Linux
venv\Scripts\activate        # Windows

# Установить зависимости для запуска тестов
pip install -r requirements.txt

Чтобы выйти из виртуального окружения: `deactivate`
```

## Запуск тестов

```bash
# Все тесты (результаты сохраняются в allure-results)
pytest

# Только один файл
pytest tests/имя_файла.py
```

## Allure-отчёт

### Запуск и просмотр отчёта

```bash
# 1. Запустить тесты (результаты сохранятся в allure-results)
pytest

# 2. Открыть отчёт в браузере
allure serve allure-results
```

### Сохранить отчёт как HTML

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

## Линтер

Конфигурация: .flake8

```bash
# Проверить код линтером
flake8 tests/
```
