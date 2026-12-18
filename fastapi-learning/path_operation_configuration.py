from enum import Enum

from fastapi import FastAPI
from pydantic import BaseModel
from starlette import (
    status,
)  # NOTE: Personally, for me it's easier to use starlette, but I also can use FastAPI's status

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: set[str] = set()


# ===RESPONSE STATUS CODE===


@app.post(
    "/items/", status_code=status.HTTP_201_CREATED
)  # NOTE: I also should do it with just int or status.HTTP_STATUSCODE constant
async def create_item(item: Item) -> Item:
    return item


# ===TAGS===


@app.post("/elements/", tags=["items"])
async def create_element(element: Item):
    return element


@app.get("/elements/", tags=["items"])
async def read_elements():
    return [{"name": "Chocolate", "price": 13.2}]


@app.get("/users/", tags=["users"])
async def read_users():
    return [{"username": "yohopiratehoho"}]


# ===TAGS WITH ENUMERATION===


class Tags(Enum):
    cat_food = "cat_food"
    user_profile = "user_profile"


@app.get("/pet-food/", tags=[Tags.cat_food])
async def get_item():
    return ["super premium fishy cat food", "mega cool food for your itty kitty"]


@app.get("/visitors/", tags=[Tags.user_profile])
async def get_user_profiles():
    return ["supermegakitty", "karatedog"]


# ===SUMMARY, DESCRIPTION AND RESPONSE DESCRIPTION===


@app.post(
    "/scary-pumpkins/",
    summary="Scary pumpkins pictures!",
    description="Pictures of scary jack o latterns for halloween! Yeheheheheee!",
    response_description="The created picture as an item!!!",
)
async def read_picture(item: Item):
    return item


# ===DESCRIPTION FROM DOCSTRING===


@app.post("/pet-toys/", summary="toys for pets")
async def create_offer(item: Item):
    """
    - **name**: each offer must have a name
    - **description**: optional description for the offers
    - **price**: each offer must have a price, it can be a decimal or not
    - **tax**: optional parameter for regional tax
    - **tags**: mandatory list of tags, e.g. "ferret toys", "small toys", etc.
    """
    return item


# ===DEPRECATE A PATH OPERATION===


@app.get("/golems/", tags=["elementals"], deprecated=True)
async def get_golem(item: Item):
    return item
