import pytest
from fastapi.testclient import TestClient

from app.main import app, users, items


@pytest.fixture()
def client():
    """
    HTTP-клиент для тестов. Каждый тест получает "чистое" состояние.
    """
    # чистим "базу" перед каждым тестом
    users.clear()
    items.clear()
    from app.main import _next_item_id
    # сброс счётчика id
    import app.main as main_module
    main_module._next_item_id = 1

    with TestClient(app) as c:
        yield c
