from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float = 10.5
    tags: list[str] = []


# ===RESPONSE MODEL ENCODING PARAMETERS===

items = {
    "foo": {"name": "Foo", "price": 50.2},
    "bar": {"name": "Bar", "description": "For bartenders.", "price": 62, "tax": 20.2},
    "baz": {"name": "Baz", "description": None, "price": 50.2, "tax": 10.5, "tags": []},
}


@app.get(
    "/items/", response_model=Item, response_model_exclude_unset=True
)  # NOTE: exclude_unset in response model let's us omit data from HTTP request if they were not set, e.g. data with default values if weren't set.
async def read_items_01(item_id: str):
    return items[item_id]


# ===RESPONSE_MODEL_INCLUDE AND RESPONSE_MODEL_EXCLUDE===


@app.get("/items/", response_model_include={"name", "descriptions"})
async def read_item_name(item_id: str):
    return items[item_id]


@app.get("/items/{item_id}/public", response_model=Item, response_model_exclude={"tax"})
async def read_item_public_data(item_id: str):
    return items[item_id]
