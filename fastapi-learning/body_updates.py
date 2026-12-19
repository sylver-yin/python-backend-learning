from typing import Literal

from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float | Literal["Free"]
    tax: float = 10.5
    tags: list[str] = []


items = {
    "toy_great_sword": {
        "name": "Toy great sword",
        "description": "Toy for cosplayes, based on Monster Hunter greatsword.",
        "price": 89.33,
        "tax": 12.0,
        "tags": ["cosplay", "toy", "videogame"],
    },
    "red_paint": {
        "name": "red paint",
        "price": 22.90,
        "tags": ["paint", "for home"],
    },
    "pasta": {
        "name": "Pasta for carbonara",
        "description": "None description added.",
        "price": "Free",
    },
}


@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: str):
    return items[item_id]


# ===UPDATE REPLACING WITH PUT===


@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: str, item: Item):
    update_item_encoded = jsonable_encoder(item)
    items[item_id] = update_item_encoded
    return update_item_encoded


# ===USING PYDANTIC'S EXCLUDE_UNSET PARAMETER===


@app.patch("/items/{item_id}")
async def partially_update_item(item_id: str, item: Item) -> Item:
    stored_item_data = items[item_id]
    stored_item_model = Item(**stored_item_data)
    update_data = item.model_dump(exclude_unset=True)
    updated_item = stored_item_model.model_copy(update=update_data)
    items[item_id] = jsonable_encoder(updated_item)
    return updated_item
