.PHONY: install test test-ui test-api test-smoke test-regression allure clean

install:
	pip install -r requirements.txt

# ── run all tests ─────────────────────────────────────────────────────────────
test:
	pytest tests/

# ── run by type ───────────────────────────────────────────────────────────────
test-ui:
	pytest tests/ui/ -m ui

test-api:
	pytest tests/api/ -m api

# ── run by suite ──────────────────────────────────────────────────────────────
test-smoke:
	pytest -m smoke

test-regression:
	pytest -m regression

# ── parallel ──────────────────────────────────────────────────────────────────
test-parallel:
	pytest tests/ -n auto

# ── Selenoid ──────────────────────────────────────────────────────────────────
test-selenoid:
	TEST_ENV=selenoid pytest tests/ui/ -m ui

# ── Allure ────────────────────────────────────────────────────────────────────
allure:
	allure serve allure-results

allure-report:
	allure generate allure-results -o allure-report --clean

# ── clean ─────────────────────────────────────────────────────────────────────
clean:
	rm -rf allure-results allure-report logs __pycache__ .pytest_cache
