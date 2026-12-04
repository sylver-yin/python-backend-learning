from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


class User(BaseModel):
    user_name: str
    full_name: str | None = None


@app.put("/items/{item_id}")
async def update_items(
    item_id: int,
    item: Item,
    user: User,
    importance: Annotated[int, Body(gt=0)],
    q: str | None = None,
):
    item_dict = item.model_dump()
    if item.tax is not None or item.tax > 0:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    results = {
        "item_id": item_id,
        "item": item_dict,
        "user": user,
        "importance": importance,
    }
    if q:
        results.update({"q": q})
    return results


# ===Embed a single body parameter===


@app.put("/elements/{element_id}")
async def update_element(element_id: int, item: Annotated[Item, Body(embed=True)]):
    results = {"item_id": element_id, "item": item}
    return results
