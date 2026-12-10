from typing import Annotated

from fastapi import FastAPI, Header
from pydantic import BaseModel

app = FastAPI()

# ===COOKIES WITH PYDANTIC MODEL===


class CommonHeaders(BaseModel):
    model_config = {"extra": "forbid"}

    host: str
    save_data: bool
    if_modified_since: str | None = None
    traceparent: str | None = None
    x_tag: list[str] = []


@app.get("/items/")
async def read_items(headers: Annotated[CommonHeaders, Header()]):
    return headers


# ===OPTIONAL HEADER PARAMETER===


class ClientHeaders(BaseModel):
    x_client_name: str
    x_client_version: str


@app.get("/elements/")
async def read_client(client: Annotated[ClientHeaders | None, Header()] = None):
    return client
