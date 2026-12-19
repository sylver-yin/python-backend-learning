from datetime import datetime

from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel

fake_db = {}


class Item(BaseModel):
    title: str
    timestamp: datetime
    description: str | None = None


app = FastAPI()


@app.put("/items/{item_id}")
def update_item(id: str, item: Item):
    json_compitable_item_data = jsonable_encoder(item)
    fake_db[id] = json_compitable_item_data
