# ParaBank Test Automation Framework

Production-ready фреймворк автоматизации тестирования для [ParaBank](https://parabank.parasoft.com/parabank) — демо-банка от Parasoft.

## Стек

- **Python 3.14** + **pytest 8.3**
- **Selenium 4.27** — UI автоматизация
- **Selenoid** — удалённый запуск браузеров
- **requests** — API тесты
- **Allure** — отчёты
- **Faker** — генерация тестовых данных
- **Page Object Model** — архитектурный паттерн

## Структура проекта

```
parabank_test/
├── config/                    # конфиги окружений
│   ├── settings.py
│   └── environments/
│       ├── local.json         # локальный Chrome
│       └── selenoid.json      # удалённый Selenoid
├── src/
│   ├── ui/
│   │   ├── base_page.py       # базовый класс всех страниц
│   │   └── pages/             # Page Objects
│   ├── api/
│   │   ├── base_client.py     # HTTP клиент
│   │   └── clients/           # клиенты по доменам
│   └── utils/                 # логгер, driver factory, allure utils
├── tests/
│   ├── ui/                    # UI тесты (Selenium)
│   └── api/                   # API тесты (requests)
├── selenoid/                  # конфиг Selenoid
├── conftest.py                # глобальные фикстуры
└── pytest.ini                 # настройки pytest
```

## Быстрый старт

### 1. Клонировать и установить зависимости

```bash
git clone <repo-url>
cd parabank_test
python -m pip install -r requirements.txt
```

### 2. Запустить тесты

```powershell
# API тесты (не нужен браузер, быстро ~3 сек)
python -m pytest tests/api/ -m api -v

# UI тесты локально (нужен Chrome)
python -m pytest tests/ui/ -m ui -v

# Smoke тесты
python -m pytest -m smoke -v

# Все тесты
python -m pytest tests/ -v
```

### 3. Открыть Allure отчёт

```powershell
allure serve allure-results
```

## Запуск через Selenoid

Selenoid позволяет запускать браузеры удалённо (без открытия окна Chrome).

### Установка (один раз)

Скачай [selenoid.exe](https://github.com/aerokube/selenoid/releases/latest) для Windows и положи в папку `selenoid/`.

### Запуск Selenoid

```powershell
Start-Process -FilePath "selenoid\selenoid.exe" `
  -ArgumentList "-conf", "selenoid\browsers.json", "-listen", ":4444", "-limit", "5" `
  -WindowStyle Hidden
```

### Запуск тестов через Selenoid

```powershell
$env:TEST_ENV = "selenoid"
python -m pytest tests/ui/ -m ui -v
```

### Selenoid UI (мониторинг сессий)

```powershell
# Запустить Selenoid UI (видно что делает браузер в реальном времени)
docker compose -f selenoid/docker-compose.yml up -d selenoid-ui
# Открыть в браузере: http://localhost:8080
```

## Маркеры тестов

| Маркер | Описание |
|--------|---------|
| `@pytest.mark.ui` | UI тесты (Selenium) |
| `@pytest.mark.api` | API тесты (requests) |
| `@pytest.mark.smoke` | Быстрая проверка основных функций |
| `@pytest.mark.regression` | Полная регрессия |

```powershell
python -m pytest -m "ui and smoke"   # UI smoke тесты
python -m pytest -m "api"            # все API тесты
python -m pytest -k "login"          # тесты с "login" в имени
```

## Окружения

Переключение через переменную окружения `TEST_ENV`:

```powershell
$env:TEST_ENV = "local"    # (по умолчанию) локальный Chrome
$env:TEST_ENV = "selenoid" # удалённый Selenoid
```

Можно также переопределить отдельные параметры:

```powershell
$env:BASE_URL = "http://localhost:8080/parabank"
$env:BROWSER = "firefox"
$env:HEADLESS = "true"
```

## Текущий статус

| Suite | Тестов | Статус |
|-------|--------|--------|
| API | 9 | ✅ 8 passed, 1 skipped |
| UI (local) | 6 | ✅ 6 passed |
| UI (selenoid) | 6 | ✅ 6 passed |

**Пропущен:** `test_transfer_funds` — у демо-аккаунта `john` только один счёт.

## Особенности демо-сайта

- Аккаунт `john` / `demo`, customerId = `12212`
- Демо-сайт принимает **любой пароль** для предустановленных аккаунтов
- API возвращает `400` (не `404`) для несуществующих ресурсов

## Архитектура

```
tests/
  └── test_login.py           # только assert-ы
        ↓ использует
  conftest.py (фикстуры)      # создаёт driver/client, убирает после теста
        ↓ использует
  src/ui/pages/login_page.py  # знает где кнопки и поля
        ↓ наследует
  src/ui/base_page.py         # умеет кликать, ждать, делать скриншот
        ↓ использует
  src/utils/driver_factory.py # создаёт Chrome или Remote (Selenoid)
        ↓ читает
  config/settings.py          # local.json / selenoid.json
```

Каждый слой знает только о своём соседе снизу. Тест не знает про Selenium. Page Object не знает про конфиг.
