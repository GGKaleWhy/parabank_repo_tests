# CLAUDE.md — контекст проекта для новых сессий

> Этот файл читается Claude Code автоматически при каждом старте сессии.
> Обновляй его после значимых изменений в проекте.

---

## Что это за проект

**Production-ready фреймворк автоматизации тестирования** для демо-банка [ParaBank](https://parabank.parasoft.com/parabank).

Создан с нуля в мае 2026 года. Покрывает UI (Selenium) и API (requests) тесты.

## Стек

| Слой | Технология |
|------|-----------|
| Язык | Python 3.14 |
| Test runner | pytest 8.3.5 |
| UI автоматизация | Selenium 4.27 |
| Удалённый браузер | Selenoid (нативный .exe) |
| API тесты | requests 2.32 |
| Отчёты | Allure 2.13 |
| Тестовые данные | Faker 30 |
| Паттерн UI | Page Object Model |

## Структура проекта

```
parabank_test/
├── CLAUDE.md                  ← этот файл (контекст для AI)
├── README.md                  ← документация для людей
├── requirements.txt
├── pytest.ini                 ← маркеры, allure, logging
├── conftest.py                ← глобальные фикстуры + screenshot-on-fail hook
├── Makefile                   ← команды для Linux/Mac
├── run_tests.ps1              ← команды для Windows PowerShell
│
├── config/
│   ├── settings.py            ← загружает JSON конфиг + env-var overrides
│   └── environments/
│       ├── local.json         ← локальный Chrome (TEST_ENV=local)
│       └── selenoid.json      ← Selenoid на :4444 (TEST_ENV=selenoid)
│
├── src/
│   ├── ui/
│   │   ├── base_page.py       ← BasePage: wait-helpers, click, type, screenshot
│   │   └── pages/
│   │       ├── login_page.py
│   │       ├── home_page.py
│   │       └── register_page.py
│   ├── api/
│   │   ├── base_client.py     ← BaseApiClient (Session, logging, Allure steps)
│   │   └── clients/
│   │       └── parabank_client.py  ← методы REST API ParaBank
│   └── utils/
│       ├── driver_factory.py  ← создаёт WebDriver (local / Selenoid)
│       ├── logger.py          ← файловый + консольный логгер
│       └── allure_utils.py    ← attach screenshot/html
│
├── tests/
│   ├── conftest.py            ← driver, api_client фикстуры
│   ├── ui/
│   │   ├── conftest.py        ← login_page, home_page, authenticated_driver
│   │   ├── test_login.py      ← 4 теста: вход, неверный юзер, пустые поля, выход
│   │   └── test_register.py   ← 2 теста: успешная регистрация, дубликат логина
│   └── api/
│       ├── conftest.py        ← client, customer_id фикстуры
│       ├── test_accounts.py   ← 6 тестов: счета, транзакции, перевод
│       └── test_customers.py  ← 3 теста: получение клиента, несуществующий
│
└── selenoid/
    ├── browsers.json          ← конфиг Selenoid (ChromeDriver 148.0)
    ├── docker-compose.yml     ← Selenoid-UI в Docker (порт 8080)
    └── selenoid.exe           ← нативный бинарник (в .gitignore!)
```

## Текущий статус тестов (май 2026)

| Suite | Passed | Skipped | Failed |
|-------|--------|---------|--------|
| API (9 тестов) | 8 | 1 | 0 |
| UI local (6 тестов) | 6 | 0 | 0 |
| UI selenoid (6 тестов) | 6 | 0 | 0 |

**Пропущен:** `test_transfer_funds` — у demo-аккаунта `john` только 1 счёт.

## Важные особенности ParaBank demo

- **Демо-сайт:** `https://parabank.parasoft.com/parabank`
- **API base:** `https://parabank.parasoft.com/parabank/services/bank`
- **Предустановленный аккаунт:** `john` / `demo`, customerId = `12212`
- **Любой пароль работает** для аккаунта `john` — это особенность публичного демо
- **API:** ParaBank возвращает `400` (не `404`) для несуществующих ресурсов
- После успешной регистрации заголовок `"Welcome {username}"` (не просто `"Welcome"`)

## Selenoid на Windows — архитектура

На Windows Docker Desktop не позволяет Selenoid внутри контейнера создавать дочерние контейнеры (проблема Docker API версий). Поэтому используем:

```
pytest → webdriver.Remote(:4444)
              ↓
        selenoid.exe  (нативный, порт 4444)
              ↓
        chromedriver.exe v148.0
        C:\Users\Guts\.cache\selenium\chromedriver\win64\148.0.7778.178\
              ↓
        Chrome браузер
```

Selenoid-UI (для мониторинга сессий) запущен в Docker на порту 8080:
```
docker compose -f selenoid/docker-compose.yml up -d selenoid-ui
```

## Команды запуска

```powershell
# Зависимости
python -m pip install -r requirements.txt

# Все тесты
python -m pytest tests/

# API тесты
python -m pytest tests/api/ -m api

# UI тесты локально
python -m pytest tests/ui/ -m ui

# UI тесты через Selenoid (нужно сначала запустить Selenoid)
$env:TEST_ENV = "selenoid"
python -m pytest tests/ui/ -m ui

# Smoke тесты
python -m pytest -m smoke

# Allure отчёт
allure serve allure-results
```

## Запуск Selenoid (каждый раз после перезагрузки ПК)

```powershell
Start-Process -FilePath "e:\QA\parabank_test\selenoid\selenoid.exe" `
  -ArgumentList "-conf", "e:\QA\parabank_test\selenoid\browsers.json", "-listen", ":4444", "-limit", "5" `
  -WindowStyle Hidden
```

## Как расширять проект

- **Новая страница:** создай класс в `src/ui/pages/`, унаследуй от `BasePage`
- **Новый API метод:** добавь метод в `src/api/clients/parabank_client.py`
- **Новые тесты:** создай файл `tests/ui/test_*.py` или `tests/api/test_*.py`
- **Новое окружение:** добавь JSON в `config/environments/` и используй `TEST_ENV=name`

## Что можно сделать дальше

- [ ] Добавить тесты для Transfer Funds (UI)
- [ ] Добавить тесты для Bill Pay (API + UI)
- [ ] Добавить тесты для Open New Account
- [ ] Настроить GitHub Actions CI/CD pipeline
- [ ] Добавить параллельный запуск (`pytest-xdist`)
- [ ] Добавить тесты производительности (response time assertions)
- [ ] Настроить Allure TestOps для истории запусков
