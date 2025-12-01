# API Test Automation – FastAPI Demo

This repository contains a small demo project for **API test automation in Python**.

## Tech stack

- FastAPI – demo backend service
- pytest – test runner
- FastAPI TestClient – HTTP client for tests
- GitHub Actions – CI pipeline

## Project structure

- `app/main.py` – simple FastAPI application with:
  - `/auth/register` and `/auth/login`
  - CRUD endpoints for `/items`
- `tests/` – automated tests:
  - `test_auth.py` – authentication tests
  - `test_items.py` – CRUD tests
  - `conftest.py` – shared pytest fixtures

## How to run tests locally

```bash
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
