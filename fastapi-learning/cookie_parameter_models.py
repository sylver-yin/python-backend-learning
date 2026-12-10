from typing import Annotated

from fastapi import Cookie, FastAPI
from pydantic import BaseModel

app = FastAPI()

# ===COOKIES WITH PYDANTIC MODEL===


class Cookies(BaseModel):
    model_config = {"extra": "frobid"}

    session_id: str
    fatebook_tracker: str | None = None
    googall_tracker: str | None = None


@app.get("/items/")
async def read_items(cookies: Annotated[Cookies, Cookie()]):
    return cookies


# ===OPTIONAL COOKIE PARAMETERS===


class Preferences(BaseModel):
    locale: str
    theme: str


@app.get("/profile/")
async def show_profile(preferences: Annotated[Preferences | None, Cookie()] = None):
    return preferences
