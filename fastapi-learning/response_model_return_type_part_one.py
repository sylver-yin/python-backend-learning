from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()

# ===RETURN TYPE===


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: list[str] = []


@app.post("/items/")
async def create_item_01(
    item: Item,
) -> Item:  # NOTE: This annotation works after all operations, and only for client, not for server. So for client it will do silent deletion of everything that is not required data.
    return item


@app.get("/items/")
async def read_items_01() -> list[Item]:
    return [Item(name="Portal Gun", price=42.0), Item(name="Plumbus", price=32.0)]


# ===RESPONSE_MODEL PARAMETER===


@app.post(
    "/items/", response_model=Item
)  # NOTE: The result is same as with only -> Item, but it helps redactor to not conflict. Also it's a parameter of decorator, not part of a path.
async def create_item_02(item: Item) -> Any:
    return item


@app.get("/items/", response_model=list[Item])
async def read_items_02() -> Any:
    return [{"name": "Portal Gun", "price": 42.0}, {"name": "Plumbus", "price": 32.0}]


# ===RETURN THE SAME INPUT DATA===


class UserIn(BaseModel):
    username: str
    password: str
    email: EmailStr
    full_name: str | None = None


@app.post("/users/")
async def create_user_01(user: UserIn) -> UserIn:
    return user  # NOTE: I MUST NEVER DO THIS IN PRODUCTION!!!


# ===ADD AN OUTPUT MODEL===


class UserOut(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None


@app.post("/users/", response_model=UserOut)
async def create_user_02(user: UserIn) -> Any:
    return user


# ===RETURN TYPE AND DATA FILTERING===


class BaseUser(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None


class UserIn(BaseUser):
    password: str


@app.post("/users/")
async def create_user_03(user: UserIn) -> BaseUser:
    return user
