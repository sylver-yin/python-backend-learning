from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# ===FIELD ADDITIONAL ARGUMENTS===


class Item(BaseModel):
    name: str = Field(examples=["Keyboard"])
    description: str | None = Field(default=None, examples=["Keyboard for gaming."])
    price: float = Field(gt=0, examples=[78, 39.99])
    tax: float | None = Field(default=None, examples=[3, 3.9])


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    results = {"item_id": item_id, "item": item}
    return results


# ===BODY WITH MULTIPLE EXAMPLES===


class Element(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/elements/{element_id}")
async def update_elements(
    element_id: int,
    element: Annotated[
        Element,
        Body(
            examples=[
                {
                    "name": "Cat",
                    "description": "Calico kitty",
                    "price": 10.99,
                    "tax": 0.99,
                },
                {"name": "bike", "price": 80.33},
                {"name": "Gamepad", "price": 23.0, "tax": 0.9},
                {
                    "name": "plush kitten",
                    "description": "best plushie",
                    "price": 999.999,
                },
            ]
        ),
    ],
):
    results = {"element_id": element_id, "element": element}
    return results
