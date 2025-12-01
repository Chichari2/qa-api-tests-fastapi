from fastapi import status


def test_register_new_user_success(client):
    payload = {"email": "user@example.com", "password": "secret"}
    response = client.post("/auth/register", json=payload)

    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["email"] == payload["email"]


def test_register_existing_user_returns_409(client):
    payload = {"email": "user@example.com", "password": "secret"}
    # первый раз — успешная регистрация
    client.post("/auth/register", json=payload)

    # второй раз — конфликт
    response = client.post("/auth/register", json=payload)

    assert response.status_code == status.HTTP_409_CONFLICT
    assert response.json()["detail"] == "User already exists"


def test_login_success_after_register(client):
    payload = {"email": "user@example.com", "password": "secret"}
    client.post("/auth/register", json=payload)

    response = client.post("/auth/login", json=payload)

    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert body["email"] == payload["email"]
    assert body["authenticated"] is True


def test_login_with_wrong_password_fails(client):
    payload = {"email": "user@example.com", "password": "secret"}
    client.post("/auth/register", json=payload)

    bad_payload = {"email": "user@example.com", "password": "wrong"}
    response = client.post("/auth/login", json=bad_payload)

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json()["detail"] == "Invalid credentials"


def test_login_non_existing_user_fails(client):
    payload = {"email": "ghost@example.com", "password": "secret"}
    response = client.post("/auth/login", json=payload)

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json()["detail"] == "Invalid credentials"
