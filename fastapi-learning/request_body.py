from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


app = FastAPI()

# ===REQUEST BODY===


@app.post("/items/")
async def create_item(item: Item):
    item_dict = item.model_dump()
    # NOTE: model_dump() creates a shallow copy of basemodel that we made, which means that first it's validated by pydantic and then we can add something to it's copy.
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


# ===REQUEST BODY + PATH + QUERY PARAMETERS===


@app.put("items/{item_id}")
async def update_item(item_id: int, item: Item, q: str | None = None):
    result = {
        "item_id": item_id,
        **item.model_dump(),
    }  # NOTE: In general, **kwargs works here just vice-versa to the **kwargs in function declaration, meaning, they unpacking the dict.
    if q:
        result.update({"q": q})
    return result
