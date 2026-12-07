# ===USING OPENAPI EXAMPLES PARAMETER===

from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/items/{item_id}")
async def update_item(
    *,
    item_id: int,
    item: Annotated[
        Item,
        Body(
            openapi_examples={
                "normal": {
                    "summary": "A normal example",
                    "description": "A **normal** item works correctly.",
                    "value": {
                        "name": "Shirt",
                        "description": "White shirt.",
                        "price": 6.99,
                        "tax": 3.00,
                    },
                },
                "converted": {
                    "summary": "An example with converted data",
                    "description": "FastAPI can convert price `strings` to actual `numbers` automatically.",
                    "value": {"name": "Steel door", "price": "34.99"},
                },
                "invalid": {
                    "summary": "Invalid data is rejected with an error",
                    "value": {"name": "big plush bat", "price": "nineteen dollars"},
                },
            }
        ),
    ],
):
    results = {"item_id": item_id, "item": Item}
    return results
