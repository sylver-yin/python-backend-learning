from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel, HttpUrl

app = FastAPI()


class Image(BaseModel):
    url: HttpUrl
    name: str


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: set[str] = set()
    images: list[Image] | None = None


class Offer(BaseModel):
    name: str
    description: str | None = None
    price: float
    items: list[Item]


# ===NESTED MODELS===


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Annotated[Item, Body(embed=True)]):
    results = {"item_id": item_id, "item": item}
    return results


# ===DEEPLY NESTED MODELS===


@app.post("/offers/")
async def create_offer(offer: Offer):
    return offer


# ===BODIES OF PURE LISTS===


@app.post("/images/multiple/")
async def create_multiple_images(images: list[Image]):
    return images


# ===BODIES OF ARBITRARY DICTS===


@app.post("/index-weights/")
async def create_index_weights(weights: dict[int, float]):
    return weights
