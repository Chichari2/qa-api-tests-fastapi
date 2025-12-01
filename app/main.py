
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr
from typing import Dict

app = FastAPI(title="Demo FastAPI service for QA automation")

# ====== MODELS ======


class RegisterPayload(BaseModel):
    email: EmailStr
    password: str


class LoginPayload(BaseModel):
    email: EmailStr
    password: str


class ItemCreate(BaseModel):
    name: str
    description: str | None = None


class Item(ItemCreate):
    id: int


# ====== IN-MEMORY "DB" ======

users: Dict[str, str] = {}
items: Dict[int, Item] = {}
_next_item_id = 1


def _get_next_item_id() -> int:
    global _next_item_id
    item_id = _next_item_id
    _next_item_id += 1
    return item_id


# ====== AUTH ENDPOINTS ======


@app.post("/auth/register", status_code=status.HTTP_201_CREATED)
def register(payload: RegisterPayload):
    if payload.email in users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists",
        )
    if len(payload.password) < 4:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password too short",
        )
    users[payload.email] = payload.password
    return {"email": payload.email}


@app.post("/auth/login")
def login(payload: LoginPayload):
    if payload.email not in users:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    if users[payload.email] != payload.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    # В реальности тут был бы JWT, но для теста достаточно флага
    return {"email": payload.email, "authenticated": True}


# ====== ITEMS CRUD ======


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate):
    item_id = _get_next_item_id()
    item = Item(id=item_id, **payload.dict())
    items[item_id] = item
    return item


@app.get("/items", response_model=list[Item])
def list_items():
    return list(items.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        )
    return items[item_id]


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        )
    del items[item_id]
    return None
